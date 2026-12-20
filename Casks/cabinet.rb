cask "cabinet" do
  version "1.3.1"
  sha256 "b541840642cb3e737521ac3b2645dd6b44777d73b0a64f97153ef152b984b9a8"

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
