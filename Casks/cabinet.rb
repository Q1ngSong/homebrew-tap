cask "cabinet" do
  version "1.3.0"
  sha256 "033de95692dedb0e8b0a1eb3c019c9be0dd2596d2a354b80c0233ad591eb0930"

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
