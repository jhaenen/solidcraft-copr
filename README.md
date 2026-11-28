# SolidCraft for Fedora (COPR)

[![COPR build status](https://copr.fedorainfracloud.org/coprs/blackhawk/SolidCraft/package/solidcraft/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/blackhawk/SolidCraft/package/solidcraft/)

Unofficial Fedora packages of [SolidCraft](https://github.com/tangency-labs/solidcraft), built in
[blackhawk/SolidCraft](https://copr.fedorainfracloud.org/coprs/blackhawk/SolidCraft/).

```sh
sudo dnf copr enable blackhawk/SolidCraft
sudo dnf install solidcraft
```

## How it updates

- `.github/workflows/update.yml` runs daily. When upstream has a newer release it bumps
  `solidcraft.spec` and pushes; the push triggers a COPR rebuild through the GitHub webhook.
- The same workflow fails (and GitHub emails) while the latest COPR build is failed.
- COPR builds the SRPM with `.copr/Makefile` (make_srpm method).

## Why it repackages upstream's binaries

The package is made from upstream's own Linux release archives
(`solidcraft-<version>-linux-{x86_64,aarch64}.tar.gz`), not compiled on COPR. COPR's builders
have 4 CPUs and 7.6 GB of RAM with the buildroot on tmpfs, and the `solidcore` kernel crate
needs 5.7-6.3 GB in a single rustc process (no profile setting brings it lower), so source
builds swapped until the 18 h timeout. See upstream
[#18038](https://github.com/tangency-labs/solidcraft/issues/18038) for the same problem on AUR.
