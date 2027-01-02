%global app_id io.tangencylabs.solidcraft

# Repackages upstream's prebuilt Linux binaries (from its release CI) instead of compiling.
# Compiling from source does not fit COPR's builders (4 CPUs, 7.6 GB RAM, buildroot on tmpfs):
# the solidcore kernel crate alone needs 5.7-6.3 GB in one rustc process, so the builder swaps
# and every build since 0.40.1 hit the 18 h timeout. The binaries are already stripped and carry
# no debug info, so there is no debuginfo package.
%global debug_package %{nil}

Name:           solidcraft
Version:        0.80.0
Release:        1%{?dist}
Summary:        Open-source parametric 3D CAD application built in pure Rust

License:        MIT OR Apache-2.0
URL:            https://github.com/tangency-labs/solidcraft
# Both archives go into the SRPM; %%prep unpacks the one for the build architecture.
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}-linux-x86_64.tar.gz
Source1:        %{url}/releases/download/v%{version}/%{name}-%{version}-linux-aarch64.tar.gz

# Upstream only publishes Linux binaries for these architectures.
ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils
BuildRequires:  appstream

# The binaries only link glibc (>= 2.35) and libgcc_s; windowing and the GPU are dlopen()ed at
# runtime, so list them by hand (same set as upstream's packaging/linux/nfpm.yaml).
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libXcursor.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       (libvulkan.so.1()(64bit) or libEGL.so.1()(64bit))
Recommends:     mesa-vulkan-drivers
Recommends:     xdg-desktop-portal

# The project was called SolveCraft before 0.8.
Obsoletes:      solvecraft < %{version}-%{release}
Provides:       solvecraft = %{version}-%{release}

%description
SolidCraft is an open-source parametric 3D CAD application in the style of Fusion:
sketches with a constraint solver, a parametric feature timeline, components and
joints, sheet metal, and STEP, IGES, 3MF, STL and OBJ import and export.

It includes solidcraft-cli, a headless command runner and MCP server for AI agents.

%prep
%ifarch x86_64
%setup -q -T -b 0 -n %{name}-%{version}-linux-x86_64
%endif
%ifarch aarch64
%setup -q -T -b 1 -n %{name}-%{version}-linux-aarch64
%endif

%build
# Nothing to build: the binaries are upstream's.

%install
install -Dm755 bin/solidcraft     %{buildroot}%{_bindir}/solidcraft
install -Dm755 bin/solidcraft-cli %{buildroot}%{_bindir}/solidcraft-cli
# Upstream no longer ships the old CLI name; keep it working as a link.
ln -s solidcraft-cli %{buildroot}%{_bindir}/solvecraft-cli

install -Dm644 -t %{buildroot}%{_datadir}/applications \
  share/applications/%{app_id}.desktop \
  share/applications/%{app_id}.workshop-links.desktop
install -Dm644 -t %{buildroot}%{_datadir}/mime/packages share/mime/packages/%{app_id}.xml
install -Dm644 -t %{buildroot}%{_metainfodir} share/metainfo/%{app_id}.metainfo.xml

for s in 16 24 32 48 64 128 256 512; do
  install -Dm644 -t %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps \
    share/icons/hicolor/${s}x${s}/apps/%{app_id}.png
done

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.workshop-links.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml
%{buildroot}%{_bindir}/solidcraft-cli --version

%files
%license share/doc/solidcraft/LICENSE-MIT share/doc/solidcraft/LICENSE-APACHE
%license share/doc/solidcraft/NOTICE share/doc/solidcraft/THIRD-PARTY-LICENSES.txt
%doc share/doc/solidcraft/README.md
%{_bindir}/solidcraft
%{_bindir}/solidcraft-cli
%{_bindir}/solvecraft-cli
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/applications/%{app_id}.workshop-links.desktop
%{_datadir}/mime/packages/%{app_id}.xml
%{_metainfodir}/%{app_id}.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/%{app_id}.png

%changelog
* Sat Jan 02 2027 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.80.0-1
- Update to 0.80.0

* Fri Jan 01 2027 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.79.0-1
- Update to 0.79.0

* Thu Dec 31 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.78.0-1
- Update to 0.78.0

* Tue Dec 29 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.77.0-1
- Update to 0.77.0

* Mon Dec 28 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.76.0-1
- Update to 0.76.0

* Sun Dec 27 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.74.0-1
- Update to 0.74.0

* Sat Dec 26 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.73.0-1
- Update to 0.73.0

* Fri Dec 25 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.72.0-1
- Update to 0.72.0

* Thu Dec 24 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.71.0-1
- Update to 0.71.0

* Wed Dec 23 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.70.0-1
- Update to 0.70.0

* Tue Dec 22 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.69.1-1
- Update to 0.69.1

* Sat Dec 19 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.68.0-1
- Update to 0.68.0

* Fri Dec 18 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.67.1-1
- Update to 0.67.1

* Wed Dec 16 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.66.0-1
- Update to 0.66.0

* Tue Dec 15 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.64.0-1
- Update to 0.64.0

* Sun Dec 13 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.63.0-1
- Update to 0.63.0

* Sat Dec 12 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.62.0-1
- Update to 0.62.0

* Fri Dec 11 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.61.0-1
- Update to 0.61.0

* Thu Dec 10 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.60.2-1
- Update to 0.60.2

* Wed Dec 09 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.59.0-1
- Update to 0.59.0

* Tue Dec 08 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.58.0-1
- Update to 0.58.0

* Mon Dec 07 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.57.0-1
- Update to 0.57.0

* Sun Dec 06 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.56.0-1
- Update to 0.56.0

* Sat Dec 05 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.55.0-1
- Update to 0.55.0

* Thu Dec 03 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.54.1-1
- Update to 0.54.1

* Wed Dec 02 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.53.0-1
- Update to 0.53.0

* Sun Nov 29 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.52.0-1
- Update to 0.52.0

* Sat Nov 28 2026 blackhawk <jasper@haenenweb.nl> - 0.51.2-2
- Repackage upstream's prebuilt binaries; compiling from source hits the COPR
  build timeout (solidcore needs more RAM than the builders have)
- solvecraft-cli is now a link to solidcraft-cli (upstream dropped the shim)
- Add the solidcraft:// Workshop link handler

* Sat Nov 28 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.51.2-1
- Update to 0.51.2

* Thu Nov 26 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.50.0-1
- Update to 0.50.0

* Wed Nov 25 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.49.1-1
- Update to 0.49.1

* Tue Nov 24 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.48.1-1
- Update to 0.48.1

* Mon Nov 23 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.47.0-1
- Update to 0.47.0

* Sun Nov 22 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.46.2-1
- Update to 0.46.2

* Fri Nov 20 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.45.0-1
- Update to 0.45.0

* Wed Nov 18 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.44.1-1
- Update to 0.44.1

* Mon Nov 16 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.43.0-1
- Update to 0.43.0

* Sun Nov 15 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.42.0-1
- Update to 0.42.0

* Fri Nov 13 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.41.0-1
- Update to 0.41.0

* Thu Nov 12 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.40.1-1
- Update to 0.40.1

* Tue Nov 03 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.30.1-1
- Update to 0.30.1

* Mon Nov 02 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.30.0-1
- Update to 0.30.0

* Sun Nov 01 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.29.0-1
- Update to 0.29.0

* Sat Oct 31 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.28.0-1
- Update to 0.28.0

* Fri Oct 30 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.27.1-1
- Update to 0.27.1

* Thu Oct 29 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.26.1-1
- Update to 0.26.1

* Wed Oct 28 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.25.1-1
- Update to 0.25.1

* Tue Oct 27 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.24.0-1
- Update to 0.24.0

* Mon Oct 26 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.23.1-1
- Update to 0.23.1

* Sun Oct 25 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.22.0-1
- Update to 0.22.0

* Sat Oct 24 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.21.0-1
- Update to 0.21.0

* Fri Oct 23 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.20.0-1
- Update to 0.20.0

* Thu Oct 22 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.19.0-1
- Update to 0.19.0

* Wed Oct 21 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.18.2-1
- Update to 0.18.2

* Mon Oct 19 2026 SolidCraft COPR bot <jasper@haenenweb.nl> - 0.16.2-1
- Update to 0.16.2

* Mon Oct 19 2026 blackhawk <jasper@haenenweb.nl> - 0.16.1-1
- Initial COPR package
