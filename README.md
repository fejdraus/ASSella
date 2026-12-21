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

> For step-by-step installation instructions, Steam Deck setup guides, and troubleshooting, visit the official documentation at **[assella.pages.dev](https://assella.pages.dev/)**.
