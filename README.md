<p align="center">
  <img src="docs/logo/syntaxa.png" alt="Syntaxa logo" width="150">
</p>

<h1 align="center">Syntaxa</h1>

<p align="center">
  <strong>Syntaxa, natively on Android.</strong><br>
  A full-featured IDE on your phone, not a toy editor, not a cloud IDE.<br>
  Download. Open. Code.
</p>

<p align="center">
  <a href="https://github.com/CROGNIZANT/syntaxa/releases"><img src="https://img.shields.io/github/v/release/CROGNIZANT/syntaxa?style=flat-square&logo=github" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/CROGNIZANT/syntaxa?style=flat-square" alt="License"></a>
  <a href="https://github.com/CROGNIZANT/syntaxa/stargazers"><img src="https://img.shields.io/github/stars/CROGNIZANT/syntaxa?style=flat-square&logo=github" alt="Stars"></a>
  <a href="https://github.com/CROGNIZANT/syntaxa/issues"><img src="https://img.shields.io/github/issues/CROGNIZANT/syntaxa?style=flat-square&logo=github" alt="Issues"></a>
  <a href="https://github.com/CROGNIZANT"><img src="https://img.shields.io/badge/Sponsor-GitHub_Sponsors-EA4AAA?style=flat-square&logo=githubsponsors&logoColor=white" alt="GitHub Sponsors"></a>
</p>

<p align="center">
  <a href="#-manifesto">Manifesto</a> •
  <a href="#-who-this-is-for">Who This Is For</a> •
  <a href="#-why-now">Why Now</a> •
  <a href="#-principles">Principles</a> •
  <a href="#-our-promise">Promise</a> •
  <a href="#-features">Features</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-getting-started">Getting Started</a> •
  <a href="#-building-from-source">Build</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

---

> _What if the next great developer is holding a phone, not a laptop?_
> _What if a career in software could start without buying expensive hardware?_
> _What if all you needed was curiosity, effort, and the device already in your pocket?_

## ✊ Manifesto

What if a software career could begin from the device already in your hand?

Around the world, people are ready to learn and build.
Too many are told to wait:
wait for a laptop,
wait for better internet,
wait for better circumstances.

Syntaxa is a refusal of that waiting.
Syntaxa exists for people with talent, discipline, and ideas, but without access to expensive hardware.

We believe access to software creation should depend on effort and curiosity, not on purchasing power.
So this project brings a real development environment to Android:
real editor, real terminal, real tooling, real output.

No watered-down coding toy.
No mandatory cloud lock-in.
No "come back later when you can afford more."

If you are **ready to learn**, you should be able to **start today**.

## 👥 Who This Is For

- Learners who only have access to a smartphone.
- Developers who want a portable fallback dev environment.
- Remote contributors who need quick fixes while away from a laptop.
- Communities and educators who want lower barriers to coding access.

## 🌍 Why Now?

| Signal                    | Latest data                                                                                                                                          | Why this matters for Syntaxa                                                     |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Phone-first world         | In 2024, global smartphone shipments reached **1.24 billion**, while PC shipments were **262.7 million** (about **4.7x** more smartphones than PCs). | Many people will have a phone before they ever own a laptop.                             |
| Access is still unequal   | In 2025, **6 billion** people are online, but only **23%** of people in low-income countries use the Internet.                                       | Access to coding tools is still uneven, so lower-barrier tooling matters.                |
| Mobile is the gateway     | In 2025, **82%** of people aged 10+ own a mobile phone globally (but only **53%** in low-income economies).                                          | The most available computing device is already in people's pockets.                      |
| Cost blocks participation | In 2025, fixed broadband in low-income countries can cost **more than one quarter of average income**.                                               | Local/offline-capable workflows are not a luxury; they are necessary.                    |
| Familiar tooling wins     | In Stack Overflow Developer Survey 2025, **75.9%** of respondents reported using Visual Studio Code.                                                 | Bringing the real Code - OSS editor experience to Android reduces learning and switching friction. |

### Data Sources

1. [IDC: Worldwide Smartphone Shipments Grew 6.4% in 2024](https://www.businesswire.com/news/home/20250113500219/en/Worldwide-Smartphone-Shipments-Grew-6.4-in-2024-Despite-Macro-Challenges-according-to-IDC)
2. [IDC: The PC Market Closed out 2024 with Slight Growth](https://www.businesswire.com/news/home/20250108905115/en/The-PC-Market-Closed-out-2024-with-Slight-Growth-and-Mixed-Views-on-What-2025-Will-Bring-according-to-IDC)
3. [ITU Facts and Figures 2025: Internet use](https://www.itu.int/itu-d/reports/statistics/2025/10/15/ff25-internet-use/)
4. [ITU Facts and Figures 2025: Mobile phone ownership](https://www.itu.int/itu-d/reports/statistics/2025/10/15/ff25-mobile-phone-ownership/)
5. [ITU Facts and Figures 2025: Affordability of ICT services](https://www.itu.int/itu-d/reports/statistics/2025/10/15/ff25-affordability-of-ict-services/)
6. [Stack Overflow Developer Survey 2025: Technology (Dev IDEs)](https://survey.stackoverflow.co/2025/technology/)

## 🧭 Principles

- **Human potential first**: talent exists everywhere, even where hardware access does not.
- **Real tools, real dignity**: people deserve production-grade workflows, not watered-down substitutes.
- **Offline-first by design**: learning and working should remain possible when internet is weak or expensive.
- **Local by default**: your environment runs on your own device, on `localhost`.
- **Pathway to opportunity**: the goal is not just writing code, but opening doors to real projects and jobs.

## 🤝 Our Promise

- We will keep Syntaxa practical for low-resource conditions, not just high-end setups.
- We will prioritize reliability and usefulness over hype.
- We will build in public and listen to learners, contributors, and first-time developers.
- We will measure success by how many people can start and keep building, not installs alone.

## ✨ Features

- **Real editor**: the Code - OSS workbench, Monaco editor, Command Palette, and the features developers expect.
- **Extension Support**: Install themes, linters, language support, and more from [Open VSX](https://open-vsx.org).
- **Interface In Your Language**: The editor's interface follows the phone's language, in thirteen of them (Chinese Simplified and Traditional, Czech, French, German, Italian, Japanese, Korean, Polish, Portuguese (Brazil), Russian, Spanish, Turkish), with no language pack to install. The app's own screens are translated too, and so are the workbench's own commands, settings and walkthrough; an extension you install from Open VSX carries its own translations or none.
- **Integrated Terminal**: Full bash terminal with real PTY support (tmux, bash line editing and the Node and Python REPLs all work).
- **Batteries Included**: Node.js, Python 3, Git, npm, SSH, and essential tools bundled out of the box.
- **Offline-First**: Code without an internet connection. Everything runs locally on your device.
- **Mobile-Optimized**: Extra Key Row (Ctrl, Alt, Tab, Esc, F1-F12, symbols, cursor trackpad), touch-friendly UI, clipboard bridge.
- **SSH Out of the Box**: Bundled OpenSSH client (`ssh`, `ssh-keygen`, `scp` and `sftp`), preconfigured with sane defaults (ed25519, keepalive, `accept-new`).
- **Language Picker**: Select your languages; Ruby, Java and C/C++ install on demand, via Play Asset Delivery on Play installs, or direct download on sideloaded installs.
- **Dev Server Preview**: Preview a running dev server in an editor tab beside your code, or hand it to the device's browser. See [Dev Server Preview](docs/USER_GUIDE.md#dev-server-preview) in the user guide for the steps.

## 📸 Screenshots

<p align="center">
  <img src="docs/screenshots/03_code_editor.png" alt="Code Editor with Terminal" width="250">
  &nbsp;&nbsp;
  <img src="docs/screenshots/04_extensions.png" alt="Extensions view with the bundled extensions installed" width="250">
  &nbsp;&nbsp;
  <img src="docs/screenshots/02_terminal.png" alt="Terminal" width="250">
</p>

<p align="center">
  <em>Code editor with syntax highlighting</em> · <em>Extensions view, showing the bundled extensions</em> · <em>Terminal with Node.js, Git, and bundled tools</em>
</p>

## 🏗 Architecture

Syntaxa runs a local Code - OSS server instance on your Android device. The Syntaxa web client renders inside a WebView, and the server (Node.js) runs as a native ARM64 process. The app retains a loopback endpoint and relays HTTP and WebSocket traffic to Node through a private filesystem socket.

```mermaid
flowchart TD
  subgraph APP["Android App (Kotlin)"]
    WV["WebView"]
    WEB["Syntaxa Web Client"]
    KEY["Extra Key Row [Tab][Esc][Ctrl][Alt][F1-F12] + cursor trackpad"]
    NODE["Node.js Process (Code - OSS server, vscode-reh, ARM64)"]
    REH["Code - OSS Server (vscode-reh)"]
    EXT["Extension Host"]
    TERM["Terminal (node-pty)"]
    FS["File System / Search"]
    WV --> WEB
    NODE --> REH
    REH --> EXT
    REH --> TERM
    REH --> FS
    KEY --> WV
  end
  WEB <--> LOCAL["EditorGateway: 127.0.0.1:PORT<br/>(HTTP + WebSocket)"]
  LOCAL <-->|"Private filesystem socket"| REH
```

> For full architecture details, see the [Architecture Design Document](docs/03-ARCHITECTURE.md).

## 📱 Requirements

| Requirement  | Minimum                            |
| ------------ | ---------------------------------- |
| Android      | 10 (API 29)                        |
| Architecture | arm64-v8a                          |
| WebView      | Chrome 125+                        |
| RAM          | 4 GB recommended; the editor server's heap limit is set from it |
| Storage      | ~800 MB free to install            |

## 🚀 Getting Started

### Install

1. **Download** the APK from [Releases](https://github.com/CROGNIZANT/syntaxa/releases) and install it (arm64-v8a, Android 10 or newer).
2. Open the app. Core binaries extract automatically the first time, behind a progress bar.
3. Pick your languages (Ruby, Java 25, C/C++). They install automatically.
4. Start coding. Editor, terminal, and tools are ready.

### What's Included

| Tier                         | What                                                        | How                                                      |
| ---------------------------- | ----------------------------------------------------------- | -------------------------------------------------------- |
| **Core (Base APK)**          | Node.js, npm, Python 3, Git, Bash, SSH, tmux, make, ripgrep | Available immediately                                    |
| **Toolchains (Asset Packs)** | Ruby, Java 25, C/C++, Codex                                 | Select in Language Picker, or on the Toolchains screen for Codex: Play Asset Delivery, or direct download on sideloaded installs |

## 🔨 Building from Source

### Prerequisites

- **Android Studio** with Android API 37 SDK installed.
- **Android NDK** r27+ (for cross-compiling the native addons).
- **CMake** (on PATH, or the Android SDK's `cmake` package; builds libzmq for the Jupyter extension's addon).
- **Python** 3.x (used by the download and verification scripts).
- **Git**.

You do **not** build the editor server locally: the server tree is built once per Code - OSS version by a
separate workflow and fetched as a verified tarball by `scripts/fetch-vscode-oss.sh`.

### Build Steps

```bash
# Clone the repository
git clone https://github.com/CROGNIZANT/syntaxa.git
cd Syntaxa

# Regenerate the brand assets from branding/logo/syntaxa-source.png
python3 scripts/generate-branding-icons.py

# Build the Android app
(cd android && ./gradlew assembleDebug)

# Install on connected device
adb install android/app/build/outputs/apk/debug/app-debug.apk
```

> [!WARNING]
> **The steps above build the Android shell only.** A runnable app also needs the server tree,
> the Node runtime and the bundled tools, which the `scripts/download-*.sh` scripts fetch.
> Eight scripts cross-compile with the Android NDK: `scripts/build-native-addons.sh` (which also
> needs CMake), `scripts/build-glibc-shim.sh`, `scripts/build-exec-trampoline.sh`,
> `scripts/build-claude-shim.sh`, `scripts/build-termux-exec.sh`, `scripts/build-selfexe-shim.sh`,
> `scripts/build-move-noreplace.sh` and `scripts/download-java.sh` (which builds the Java pack's `libandroid-spawn.so`). See [CONTRIBUTING.md](CONTRIBUTING.md) for the order to run them in.

## 📦 Size Estimates

| Metric                                 | Size                 |
| -------------------------------------- | -------------------- |
| APK download (core)                    | ~210 MB              |
| + Each toolchain (on-demand)           | 11-153 MB per toolchain |
| Free space required to install         | ~800 MB              |
| Extracted to internal storage (core)   | ~603 MB              |
| Extracted, plus Ruby and Java          | ~840 MB              |
| Extracted, plus Ruby, Java and C/C++   | ~1,120 MB            |
| + Codex, on top of any of these        | +395 MB              |

The core figure, which the totals include, is the size of its files; on disk they take more,
because the filesystem allocates every file and directory in whole blocks.
The install figure includes the space needed to allocate missing files and directories
on encrypted f2fs. Setup measures their block rounding and inode blocks from the
bundled assets, plus 16 MiB for generated files and filesystem metadata, with a minimum reserve of 128 MiB. Existing files and
directories do not pay that allocation allowance again. A refusal asks for the
measured shortfall, so a partial installation needs room only for what is missing
and for rewriting one file at a time.

These figures move with the bundled tree. Measure a fresh installation from the
current assets, excluding the translations that are served directly from the APK:

```bash
python3 - <<'PYTHON'
from pathlib import Path
root = Path('android/app/src/main/assets')
files = [p for p in root.rglob('*') if p.is_file() and p.relative_to(root).parts[0] != 'nls']
directories = set()
for path in files:
    for parent in path.parents:
        if parent == root:
            break
        directories.add(parent)
logical = sum(path.stat().st_size for path in files)
overhead = sum(4096 + (-path.stat().st_size) % 4096 for path in files) + 4096 * len(directories)
required = logical + max(128 * 1048576, overhead + 16 * 1048576)
print(f'{logical / 1e6:.0f} MB extracted, fresh gate demands {required / 1e6:.0f} MB')
PYTHON
```

## 🤝 Contributing

We welcome contributions in code, docs, testing, UX feedback, and bug reports. If you care about widening access to software development, this is your project too.

```bash
# Get started
git clone https://github.com/CROGNIZANT/syntaxa.git
cd Syntaxa

# Read the contributing guide for setup details
# See CONTRIBUTING.md
```

Please read our [Contributing Guide](CONTRIBUTING.md) before submitting a Pull Request.

Quick links:

- 🐛 [Report a Bug](https://github.com/CROGNIZANT/syntaxa/issues/new?template=bug_report.yml)
- 💡 [Request a Feature](https://github.com/CROGNIZANT/syntaxa/issues/new?template=feature_request.yml)
- 📖 [Documentation](docs/)

## 📚 Documentation

| Document                                                                     | Description                                                |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [Product Requirements](docs/01-PRD.md)                                       | Vision, goals, and product scope                           |
| [Software Requirements](docs/02-SRS.md)                                      | Detailed functional & non-functional requirements          |
| [Architecture (historical)](docs/03-ARCHITECTURE.md)                         | System design and component architecture                   |
| [Technical Spec](docs/04-TECHNICAL_SPEC.md)                                  | Implementation details and technical decisions             |
| [API Spec](docs/05-API_SPEC.md)                                              | Internal API and bridge interfaces                         |
| [Security](docs/06-SECURITY.md)                                              | Security model and threat analysis                         |
| [Testing Strategy](docs/07-TESTING_STRATEGY.md)                              | Test plan and quality assurance                            |
| [Risk Matrix](docs/08-RISK_MATRIX.md)                                        | Known risks and mitigation strategies                      |
| [Development Guide](docs/09-DEVELOPMENT_GUIDE.md)                            | Pointer to CONTRIBUTING.md, which carries the build and contribution steps |
| [Release Plan](docs/10-RELEASE_PLAN.md)                                      | Release strategy, CI/CD, Play Store                        |
| [User Guide](docs/USER_GUIDE.md)                                             | How to use Syntaxa (keyboard, terminal, extensions, debugging, SSH) |
| [Milestones](MILESTONES.md)                                                  | Development milestones M0-M6                               |
| [Glossary](docs/11-GLOSSARY.md)                                              | Terms and definitions                                      |
| [Implementation Plan](docs/12-IMPLEMENTATION_PLAN.md)                        | Week-by-week task breakdown with dependencies              |
| [Third-Party Attribution](NOTICE.md)                                         | Licenses for all bundled software                          |
| [Privacy Policy](https://github.com/CROGNIZANT/syntaxa/blob/main/docs/PRIVACY_POLICY.md) | Data collection and privacy practices                      |

## 🔒 Security

If you discover a security vulnerability, please **do not** open a public issue. Instead, see our [Security Policy](SECURITY.md) for responsible disclosure instructions.

## ⚖️ Legal

Syntaxa is **not affiliated with or endorsed by Microsoft Corporation**.

The bundled editor server is built from the MIT-licensed [Code - OSS](https://github.com/microsoft/vscode) source, with this project's Android patches and branding applied before the build. Its licence and third-party notices ship inside the tree, at `android/app/src/main/assets/vscode-reh/LICENSE.txt` and `ThirdPartyNotices.txt`.

- "Visual Studio Code" is a trademark of Microsoft. Syntaxa is an independent project.
- Uses [Open VSX](https://open-vsx.org) extension registry, not Microsoft Marketplace.
- See [NOTICE.md](NOTICE.md) for third-party attribution.
- See [Privacy Policy](https://github.com/CROGNIZANT/syntaxa/blob/main/docs/PRIVACY_POLICY.md) for data practices.

## 💖 Support

Syntaxa is free and open source. If it helps you code on the go, you can support its development through [GitHub Sponsors](https://github.com/CROGNIZANT).

<a href="https://github.com/CROGNIZANT"><img src="https://img.shields.io/badge/Sponsor_on_GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="Sponsor on GitHub" height="40"/></a>

## 🌐 Connect

Built and maintained by the Syntaxa community.

---

## 📄 License

Syntaxa's **own** source (the Android app, the build scripts, and the bundled configuration) is licensed under the **MIT License**. See [LICENSE](LICENSE).

That licence does not extend to the third-party components Syntaxa downloads or bundles; each carries its own terms, listed in [NOTICE.md](NOTICE.md).

---

<p align="center">
  <a href="https://github.com/CROGNIZANT/syntaxa/issues">🐛 Issues</a> •
  <a href="https://github.com/CROGNIZANT/syntaxa/releases">📦 Releases</a> •
</p>

<p align="center">
  Made with ❤️ for mobile developers everywhere: Syntaxa
</p>
