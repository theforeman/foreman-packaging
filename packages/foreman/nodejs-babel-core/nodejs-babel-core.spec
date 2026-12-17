%global npm_name @babel/core

Name: nodejs-babel-core
Version: 7.29.20
Release: 1%{?dist}
Summary: Babel compiler core
License: MIT
Group: Development/Libraries
URL: https://babel.dev/docs/en/next/babel-core
Source0: https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.20.tgz
Source1: https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.17.tgz
Source2: https://registry.npmjs.org/@babel/core/-/core-7.29.20.tgz
Source3: https://registry.npmjs.org/@babel/generator/-/generator-7.29.20.tgz
Source4: https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.29.17.tgz
Source5: https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.29.17.tgz
Source6: https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.29.17.tgz
Source7: https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.29.20.tgz
Source8: https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.29.20.tgz
Source9: https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.29.20.tgz
Source10: https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.29.17.tgz
Source11: https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.20.tgz
Source12: https://registry.npmjs.org/@babel/parser/-/parser-7.29.20.tgz
Source13: https://registry.npmjs.org/@babel/template/-/template-7.29.17.tgz
Source14: https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.20.tgz
Source15: https://registry.npmjs.org/@babel/types/-/types-7.29.20.tgz
Source16: https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz
Source17: https://registry.npmjs.org/@jridgewell/remapping/-/remapping-2.3.5.tgz
Source18: https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.3.tgz
Source19: https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz
Source20: https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz
Source21: https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.11.44.tgz
Source22: https://registry.npmjs.org/browserslist/-/browserslist-4.29.6.tgz
Source23: https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001834.tgz
Source24: https://registry.npmjs.org/convert-source-map/-/convert-source-map-2.0.0.tgz
Source25: https://registry.npmjs.org/debug/-/debug-4.4.3.tgz
Source26: https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.508.tgz
Source27: https://registry.npmjs.org/escalade/-/escalade-3.2.0.tgz
Source28: https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz
Source29: https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz
Source30: https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz
Source31: https://registry.npmjs.org/json5/-/json5-2.2.3.tgz
Source32: https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz
Source33: https://registry.npmjs.org/ms/-/ms-2.1.3.tgz
Source34: https://registry.npmjs.org/node-releases/-/node-releases-2.0.69.tgz
Source35: https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz
Source36: https://registry.npmjs.org/semver/-/semver-6.3.2.tgz
Source37: https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.4.0.tgz
Source38: https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz
Source39: nodejs-babel-core-%{version}-package-lock.json
BuildRequires: npm >= 7
BuildRequires: nodejs-packaging
# The prep section runs node directly, so this is needed unconditionally. It
# also works around https://issues.redhat.com/browse/RHEL-137712 on RHEL 10
# before 10.3, where the nodejs major version macro does not resolve without
# node in the buildroot.
BuildRequires: /usr/bin/node
BuildArch: noarch
ExclusiveArch: %{nodejs_arches} noarch

Provides: npm(%{npm_name}) = %{version}
Provides: bundled(npm(@babel/code-frame)) = 7.29.20
Provides: bundled(npm(@babel/compat-data)) = 7.29.17
Provides: bundled(npm(@babel/core)) = 7.29.20
Provides: bundled(npm(@babel/generator)) = 7.29.20
Provides: bundled(npm(@babel/helper-compilation-targets)) = 7.29.17
Provides: bundled(npm(@babel/helper-globals)) = 7.29.17
Provides: bundled(npm(@babel/helper-module-imports)) = 7.29.17
Provides: bundled(npm(@babel/helper-module-transforms)) = 7.29.20
Provides: bundled(npm(@babel/helper-string-parser)) = 7.29.20
Provides: bundled(npm(@babel/helper-validator-identifier)) = 7.29.20
Provides: bundled(npm(@babel/helper-validator-option)) = 7.29.17
Provides: bundled(npm(@babel/helpers)) = 7.29.20
Provides: bundled(npm(@babel/parser)) = 7.29.20
Provides: bundled(npm(@babel/template)) = 7.29.17
Provides: bundled(npm(@babel/traverse)) = 7.29.20
Provides: bundled(npm(@babel/types)) = 7.29.20
Provides: bundled(npm(@jridgewell/gen-mapping)) = 0.3.13
Provides: bundled(npm(@jridgewell/remapping)) = 2.3.5
Provides: bundled(npm(@jridgewell/resolve-uri)) = 3.1.3
Provides: bundled(npm(@jridgewell/sourcemap-codec)) = 1.6.0
Provides: bundled(npm(@jridgewell/trace-mapping)) = 0.3.31
Provides: bundled(npm(baseline-browser-mapping)) = 2.11.44
Provides: bundled(npm(browserslist)) = 4.29.6
Provides: bundled(npm(caniuse-lite)) = 1.0.30001834
Provides: bundled(npm(convert-source-map)) = 2.0.0
Provides: bundled(npm(debug)) = 4.4.3
Provides: bundled(npm(electron-to-chromium)) = 1.5.508
Provides: bundled(npm(escalade)) = 3.2.0
Provides: bundled(npm(gensync)) = 1.0.0-beta.2
Provides: bundled(npm(js-tokens)) = 4.0.0
Provides: bundled(npm(jsesc)) = 3.1.0
Provides: bundled(npm(json5)) = 2.2.3
Provides: bundled(npm(lru-cache)) = 5.1.1
Provides: bundled(npm(ms)) = 2.1.3
Provides: bundled(npm(node-releases)) = 2.0.69
Provides: bundled(npm(picocolors)) = 1.1.1
Provides: bundled(npm(semver)) = 6.3.2
Provides: bundled(npm(update-browserslist-db)) = 1.4.0
Provides: bundled(npm(yallist)) = 3.1.1
AutoReq: no
AutoProv: no

%define npm_cache_dir npm_cache_%{name}-%{version}-%{release}

%description
%{summary}

%prep
# There is deliberately no setup section: every Source is consumed explicitly
# below, so the build runs in the top-level build directory. Do not name the
# setup macro here even in a comment - rpm expands macros inside comments, and
# on rpm 6 that runs it, unpacking Source0 and cd-ing into a directory that
# does not exist.
mkdir -p %{npm_cache_dir}
# npm ci installs the tree recorded in the lockfile: every entry carries a
# resolved URL and an integrity hash, and npm serves the tarballs from the
# cache primed here by content hash. No registry access is needed.
for src in %{sources}; do
  case "$src" in
    *.tgz) npm cache add --cache %{npm_cache_dir} "$src" ;;
    *-package-lock.json) cp "$src" package-lock.json ;;
    *) echo "unexpected Source, do not know how to handle it: $src" >&2; exit 1 ;;
  esac
done

# Derive package.json from the lockfile so the two cannot disagree.
node -e '
const fs = require("fs");
const lock = JSON.parse(fs.readFileSync("package-lock.json"));
fs.writeFileSync("package.json", JSON.stringify({
  name: lock.name,
  version: lock.version,
  dependencies: lock.packages[""].dependencies
}, null, 2) + "\n");
'

%build
npm ci --legacy-peer-deps --offline --cache %{_builddir}/%{npm_cache_dir} --omit optional

%install
mkdir -p %{buildroot}%{nodejs_sitelib}/%{npm_name}
cp -pfr node_modules/%{npm_name}/node_modules %{buildroot}%{nodejs_sitelib}/%{npm_name}
# npm creates a scope directory for every scope named in the lockfile, including
# scopes whose packages were all omitted, which leaves empty dirs behind.
# -delete implies -depth, so nested empties go bottom-up in a single pass.
find %{buildroot}%{nodejs_sitelib}/%{npm_name} -type d -empty -delete
cp -pfr node_modules/%{npm_name}/lib %{buildroot}%{nodejs_sitelib}/%{npm_name}
cp -pfr node_modules/%{npm_name}/package.json %{buildroot}%{nodejs_sitelib}/%{npm_name}
cp -pfr node_modules/%{npm_name}/src %{buildroot}%{nodejs_sitelib}/%{npm_name}

%clean
rm -rf %{buildroot} %{npm_cache_dir}

%files
%{nodejs_sitelib}/%{npm_name}
%license node_modules/%{npm_name}/LICENSE
%doc node_modules/%{npm_name}/README.md

%changelog
* Wed Dec 16 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.20-1
- Update to 7.29.20

* Sun Dec 13 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.19-1
- Update to 7.29.19

* Sun Dec 06 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.17-1
- Update to 7.29.17

* Sun Nov 08 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.13-1
- Update to 7.29.13

* Thu Jul 30 2026 Zach Huntington-Meath <zhunting@redhat.com> - 7.29.7-2
- Regenerate with correct npm2rpm strategy

* Thu Jul 30 2026 Zach Huntington-Meath <zhunting@redhat.com> 7.29.7-1
- Update to 7.29.7

* Thu Jul 30 2026 Zach Huntington-Meath <zhunting@redhat.com> 7.29.7-1
- Update to 7.29.7

* Thu Jul 30 2026 Zach Huntington-Meath <zhunting@redhat.com> 7.29.7-2
- Update to 7.29.7

* Sun Jun 07 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.7-1
- Update to 7.29.7

* Sun Feb 15 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.29.0-1
- Update to 7.29.0

* Sun Jan 18 2026 Foreman Packaging Automation <packaging@theforeman.org> 7.28.6-1
- Update to 7.28.6

* Sun Oct 26 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.28.5-1
- Update to 7.28.5

* Sun Sep 07 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.28.4-1
- Update to 7.28.4

* Sun Aug 17 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.28.3-1
- Update to 7.28.3

* Sun Jul 13 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.28.0-1
- Update to 7.28.0

* Tue Mar 18 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.26.10-1
- Update to 7.26.10

* Wed Feb 12 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.26.8-1
- Update to 7.26.8

* Sun Jan 26 2025 Foreman Packaging Automation <packaging@theforeman.org> 7.26.7-1
- Update to 7.26.7

* Fri Dec 13 2024 Foreman Packaging Automation <packaging@theforeman.org> 7.26.0-1
- Update to 7.26.0

* Thu Feb 01 2024 Eric D. Helms <ericdhelms@gmail.com> - 7.23.9-2
- Use --legacy-peer-deps during npm install

* Sun Jan 28 2024 Foreman Packaging Automation <packaging@theforeman.org> 7.23.9-1
- Update to 7.23.9

* Tue Jan 02 2024 Foreman Packaging Automation <packaging@theforeman.org> 7.23.7-1
- Update to 7.23.7

* Sun Dec 17 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.23.6-1
- Update to 7.23.6

* Sun Dec 03 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.23.5-1
- Update to 7.23.5

* Thu Nov 16 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.23.3-1
- Update to 7.23.3

* Sun Oct 15 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.23.2-1
- Update to 7.23.2

* Mon Oct 09 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.23.0-1
- Update to 7.23.0

* Wed Sep 13 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.22.17-1
- Update to 7.22.17

* Wed Sep 06 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.22.11-1
- Update to 7.22.11

* Fri Aug 11 2023 Foreman Packaging Automation <packaging@theforeman.org> 7.22.10-1
- Update to 7.22.10

* Tue Mar 17 2020 Zach Huntington-Meath <zhunting@redhat.com> - 7.7.4-2
- Bump packages to build for el8

* Thu Nov 28 2019 Evgeni Golov 7.7.4-1
- Update to 7.7.4

* Mon Oct 21 2019 Eric D. Helms <ericdhelms@gmail.com> - 6.26.3-3
- Build for SCL

* Fri Oct 04 2019 Eric D. Helms <ericdhelms@gmail.com> - 6.26.3-2
- Update specs to handle SCL

* Wed May 09 2018 Ewoud Kohl van Wijngaarden <ewoud@kohlvanwijngaarden.nl> 6.26.3-1
- Update to 6.26.3

* Wed Nov 01 2017 Ewoud Kohl van Wijngaarden <ewoud@kohlvanwijngaarden.nl> 6.26.0-1
- Release babel-core 6.26.0 (ericdhelms@gmail.com)
- Bump releases (frostyx@email.cz)
- Fix cannot stat 'node_modules' for el7 (jkadlcik@redhat.com)

* Sat Sep 24 2016 Eric D Helms <ericdhelms@gmail.com> 6.7.7-3
- Fix ExclusiveArch for nodejs packages on EL6 (ericdhelms@gmail.com)

* Sat Sep 24 2016 Eric D Helms <ericdhelms@gmail.com> 6.7.7-2
-

* Thu Aug 11 2016 Dominic Cleal <dominic@cleal.org> 6.7.7-1
- new package built with tito
