# Q1ngSong Homebrew Tap

Install [Cabinet (屉)](https://github.com/Q1ngSong/Cabinet), a menu bar manager for Apple Silicon Macs running macOS 27.

```sh
brew install --cask q1ngsong/tap/cabinet
```

Homebrew adds this tap automatically. Open Cabinet from **Applications** and grant **Accessibility** access to manage menu bar icons. See the [first installation guide](https://github.com/Q1ngSong/Cabinet#first-installation) for macOS verification prompts.

Cabinet can update itself. To update the Homebrew installation manually, run:

```sh
brew update
brew upgrade --cask --greedy-auto-updates q1ngsong/tap/cabinet
```

## Release updates

The [sync workflow](.github/workflows/update-cabinet.yml) checks the [latest stable release](https://github.com/Q1ngSong/Cabinet/releases/latest) every six hours. Maintainers can also run it from the Actions tab. It updates the cask only for a newer version after verifying the arm64 DMG against both the GitHub asset digest and the published SHA256SUMS file.

[Website](https://q1ngsong.github.io/Cabinet/) · [中文安装说明](https://github.com/Q1ngSong/Cabinet/blob/main/docs/README.zh-CN.md#首次安装) · [Report a packaging issue](https://github.com/Q1ngSong/homebrew-tap/issues)
