cask "cabinet" do
  version "1.3.2"
  sha256 "80b6034fe5ae73d634f3582f6ee1512c4dee61702aaf27e98b2903362bc21a88"

  url "https://github.com/Q1ngSong/Cabinet/releases/download/v#{version}/Cabinet_#{version}_arm64.dmg"
  name "Cabinet"
  name "屉"
  desc "Organize menu bar icons into switchable rows"
  homepage "https://q1ngsong.github.io/Cabinet/"

  auto_updates true
  depends_on arch: :arm64
  depends_on macos: :golden_gate

  app "Cabinet.app"
end
