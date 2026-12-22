// Mirrors the release fields install.sh reads into update-feed/releases.json, so
// installs read raw.githubusercontent.com instead of the rate-limited REST API.
module.exports = async ({ github, context, core }) => {
  const repo = context.repo;
  const branch = 'update-feed';
  const path = 'releases.json';
  const releases = await github.paginate(github.rest.repos.listReleases, {
    ...repo, per_page: 100,
  });
  const feed = releases
    .filter(release => !release.draft)
    .map(release => ({
      tag_name: release.tag_name,
      prerelease: release.prerelease,
      draft: false,
      target_commitish: release.target_commitish,
      created_at: release.created_at,
      published_at: release.published_at,
      html_url: release.html_url,
      assets: release.assets
        .filter(asset => asset.state === 'uploaded')
        .map(asset => ({
          name: asset.name,
          browser_download_url: asset.browser_download_url,
          ...(asset.digest ? { digest: asset.digest } : {}),
        })),
    }))
    .sort((a, b) => a.tag_name.localeCompare(b.tag_name, 'en'));
  const content = Buffer.from(JSON.stringify(feed, null, 2) + '\n').toString('base64');

  try {
    await github.rest.git.getRef({ ...repo, ref: `heads/${branch}` });
  } catch (error) {
    if (error.status !== 404) throw error;
    await github.rest.git.createRef({ ...repo, ref: `refs/heads/${branch}`, sha: context.sha });
  }

  let existing;
  try {
    existing = (await github.rest.repos.getContent({ ...repo, path, ref: branch })).data;
  } catch (error) {
    if (error.status !== 404) throw error;
  }
  if (existing && existing.content.replace(/\s/g, '') === content) {
    core.info('Update feed is already current.');
    return;
  }

  await github.rest.repos.createOrUpdateFileContents({
    ...repo, path, branch, content,
    message: 'Update public release feed',
    ...(existing ? { sha: existing.sha } : {}),
  });
  core.info(`Published ${feed.length} releases to ${branch}/${path}.`);
};
