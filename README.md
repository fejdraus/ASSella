<p align="center">
  <img src="docs/public/logo.png" width="128" height="128" alt="ASSella Logo" />
</p>

<h1 align="center">ASSella</h1>

<p align="center">
  <strong>Steam depot download manager with extra goodies!</strong>
</p>

<p align="center">
  SLSsteam companion built on Qt for Linux and ARM64.
</p>

<p align="center">
  <a href="https://github.com/niwia/ASSella/releases"><img src="https://img.shields.io/github/v/tag/niwia/ASSella?label=beta&color=orange" alt="Beta Release"></a>
  <a href="https://github.com/niwia/ASSella/releases/latest"><img src="https://img.shields.io/github/v/release/niwia/ASSella?label=stable&color=brightgreen" alt="Stable Release"></a>
  <a href="https://github.com/niwia/ASSella/releases"><img src="https://img.shields.io/badge/arch-x86__64%20%7C%20arm64-blue" alt="x86_64 | ARM64"></a>
  <a href="https://github.com/niwia/ASSella/stargazers"><img src="https://img.shields.io/github/stars/niwia/ASSella?color=f4c8ab" alt="GitHub Stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-blue.svg" alt="License"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/J5L022MXRU"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="ko-fi"></a>
</p>

<p align="center">
  <a href="https://assella.pages.dev/">Visit ASSella</a> &middot;
  <a href="https://assella.pages.dev/install">How to install</a> &middot;
  <a href="https://github.com/niwia/ASSella/projects">Roadmap</a> &middot;
  <a href="https://github.com/niwia/ASSella/releases">Releases</a>
</p>

---

### Quick Install

Install ASSella directly via Konsole / terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/fejdraus/ASSella/main/install.sh | bash
```

Pass options after `bash -s --`. For example, to replace an existing ASSella (including a beta build) with this fork's stable build:

```bash
curl -fsSL https://raw.githubusercontent.com/fejdraus/ASSella/main/install.sh | bash -s -- --stable
```

| Option | What it does |
|---|---|
| `--stable` / `--beta` / `--canary` | Release channel. This fork publishes stable builds only. |
| `--install`, `-i` | Install or update ASSella without the menu |
| `--with-headcrab` | Install Headcrab (SLSsteam), then ASSella |
| `--headcrab` | Run the Headcrab (SLSsteam) installer only |
| `--update`, `-u` | Update only if a newer release exists |
| `--menu`, `-m` | Open the maintenance menu |
| `--uninstall` | Remove ASSella (the AppImage, menu entry and icons; your library data in `~/.local/share/ACCELA` is kept) |
| `--restore` | Restore the original ACCELA backup |
| `--yes`, `-y` | Answer yes to all prompts |
| `--allow-downgrade` | Allow installing an older release on the same channel |
| `--skip-checksum` | Install even if the checksum does not match |
| `--server MODE` | Download source: `github` (default in this fork), `auto` or `r2`. The R2 mirror holds upstream builds only. |
| `--no-anim` | Disable installer animations |
| `--help`, `-h` | Show all options |

### Full setup with cloud saves (Linux, step by step)

Cloud saves come from [CloudRedirect](https://github.com/crghofficial/cloudredirect). Its official build does not support the current 64-bit Steam client yet; the unofficial x86-64 build by The-J-01 does: **[CloudRedirect Linux x86-64 releases](https://github.com/The-J-01/cloudredirect/releases)** (pre-releases, see [crghofficial/cloudredirect#6](https://github.com/crghofficial/cloudredirect/pull/6)). It is a preview: back up saves you care about.

1. **Install ASSella and Headcrab (SLSsteam):**
   ```bash
   curl -fsSL https://raw.githubusercontent.com/fejdraus/ASSella/main/install.sh | bash -s -- --stable --with-headcrab
   ```
2. **Enable cloud in SLSsteam:** in `~/.config/SLSsteam/config.yaml` set `DisableCloud: no`.
3. **Run Headcrab again** so it installs its CloudRedirect launcher (it only does this when `DisableCloud: no` is already set): ASSella → Settings → Health → **h3adcrab**, or
   ```bash
   curl -fsSL https://raw.githubusercontent.com/fejdraus/ASSella/main/install.sh | bash -s -- --headcrab
   ```
4. **Install the CloudRedirect app** (The-J-01 [preview 11](https://github.com/The-J-01/CloudRedirect/releases/tag/v2.6.6-linux64.11)). Use this exact file: older previews such as `CloudRedirect-2.6.6-linux64.2-x86_64.flatpak` ship a library that fails on current Steam with `Init failed ... no hooks installed`.
   ```bash
   cd ~/Downloads
   F=CloudRedirect-2.6.6-linux-steamrt64-preview11.flatpak
   curl -fLO "https://github.com/The-J-01/CloudRedirect/releases/download/v2.6.6-linux64.11/$F"
   curl -fLO "https://github.com/The-J-01/CloudRedirect/releases/download/v2.6.6-linux64.11/$F.sha256"
   sha256sum -c "$F.sha256"
   flatpak install --user --reinstall "./$F"
   flatpak run org.cloudredirect.CloudRedirect
   ```
   If a newer preview is out, take its `CloudRedirect-…-linux-steamrt64-….flatpak` name from the [releases page](https://github.com/The-J-01/CloudRedirect/releases) and put it in `F` (and the tag in the URLs).
5. **In CloudRedirect:** on **Setup** deploy the x86-64 library and CLI (they go to `~/.local/share/CloudRedirect`), then sign in to your cloud provider.
6. **Choose games:** list the games to sync under `AdditionalApps` in `~/.config/SLSsteam/config.yaml`.
7. **Restart Steam and check** that both libraries are loaded:
   ```bash
   grep -E "cloud_redirect|SLSsteam" /proc/$(pgrep -n -x steam)/maps
   ```
   CloudRedirect logs to `~/.config/CloudRedirect/cr_debug.log`; `~/.config/CloudRedirect/cloud_redirect.log` must show `CloudRedirect initialized successfully`.

To update or reinstall SLSsteam later, press **h3adcrab** again; there is no need to remove it first.

### Removal (step by step)

Remove in this order, because step 1 runs from ASSella.

1. **Headcrab and SLSsteam:** ASSella → Settings → Health → **r3set-crab**. It restores Steam's own launcher and removes the SLSsteam binaries, `~/.headcrab` and the Headcrab menu entry. `~/.config/SLSsteam` (config, game list, plugins) is kept.
2. **CloudRedirect** (optional):
   ```bash
   flatpak uninstall --user org.cloudredirect.CloudRedirect
   rm -rf ~/.local/share/CloudRedirect
   ```
   Keep `~/.config/CloudRedirect` if you may come back; it holds your provider sign-in. Saves already in the cloud stay there.
3. **ASSella:**
   ```bash
   curl -fsSL https://raw.githubusercontent.com/fejdraus/ASSella/main/install.sh | bash -s -- --uninstall
   ```
   Your library data in `~/.local/share/ACCELA` is kept; delete that folder too for a full cleanup.

If Steam is installed as a Flatpak, the SLSsteam and CloudRedirect folders are under `~/.var/app/com.valvesoftware.Steam/` instead.

> For step-by-step installation instructions, Steam Deck setup guides, and troubleshooting, visit the official documentation at **[assella.pages.dev](https://assella.pages.dev/)**.
