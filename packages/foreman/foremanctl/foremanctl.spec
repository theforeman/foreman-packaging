%global __brp_mangle_shebangs_exclude_from ^%{_datadir}/(%{name}|forge)/collections/.*$

Name:      foremanctl
Version:   3.4.0
Release:   3%{?dist}
Summary:   Install Foreman using containers

License:   GPL-2-only
URL:       https://github.com/theforeman/foremanctl
Source:    https://github.com/theforeman/foremanctl/releases/download/%{version}/%{name}-%{version}.tar.gz

BuildArch: noarch
Requires:  python3.12-obsah >= 1.11.1

# These are needed on the target host, which is usually localhost
Recommends:  iproute
Recommends:  openssl
Recommends:  podman
Recommends:  skopeo
Recommends:  python3-libsemanage
Recommends:  python3-psycopg2
Recommends:  python3-requests
Recommends:  python3-requests-oauthlib
Recommends:  postgresql
Recommends:  (policycoreutils-python-utils if selinux-policy)
Recommends:  (foreman-fapolicyd if fapolicyd)

# Tab completion is nice to have
Recommends:  bash-completion
Recommends:  python3-argcomplete

%description
Install Foreman using containers. They are deployed as podman quadlets.

%package forge
Summary:   Development CLI for foremanctl
Requires:  %{name} = %{version}-%{release}

%description forge
The forge command provides development and testing workflows for foremanctl.

%prep
%setup -q -n %{name}-%{version}

%build
cat > inventories/inventory <<INVENTORY
[quadlet]
localhost ansible_connection=local

[proxy]
localhost ansible_connection=local
INVENTORY

sed -i '/^OBSAH_BASE=/ s|=.\+|=%{_datadir}/%{name}|' %{name}
sed -i '/^OBSAH_INVENTORY=/ s|=.\+|=%{_sysconfdir}/%{name}/inventory|' %{name}
sed -i '/^OBSAH_STATE=/ s|=.\+|=%{_sharedstatedir}/%{name}|' %{name}
sed -i '/^ANSIBLE_COLLECTIONS_PATH=/ s|=.\+|=%{_datadir}/%{name}/collections|' %{name}
sed -i '/^ANSIBLE_LOG_PATH=/ s|=.\+|=%{_localstatedir}/log/%{name}/%{name}.log|' %{name}
sed -i '/^export ANSIBLE_LOG_PATH/ a ANSIBLE_COLLECTIONS_ON_ANSIBLE_VERSION_MISMATCH=ignore\nexport ANSIBLE_COLLECTIONS_ON_ANSIBLE_VERSION_MISMATCH' %{name}

sed -i '/^OBSAH_BASE=/ s|=.\+|=%{_datadir}/%{name}|' forge
sed -i '/^OBSAH_INVENTORY=/ s|=.\+|=%{_sysconfdir}/%{name}/inventory|' forge
sed -i '/^OBSAH_STATE=/ s|=.\+|=%{_sharedstatedir}/%{name}|' forge
sed -i '/^ANSIBLE_COLLECTIONS_PATH=/ s|=.*|=%{_datadir}/forge/collections|' forge

%install
install -d -m0755 %{buildroot}%{_sysconfdir}/%{name}
install -d -m0755 %{buildroot}%{_datadir}/%{name}
install -d -m0755 %{buildroot}%{_datadir}/forge
install -d -m0755 %{buildroot}%{_bindir}
install -d -m0750 %{buildroot}%{_sharedstatedir}/%{name}
install -d -m0750 %{buildroot}%{_localstatedir}/log/%{name}
install -d -m0750 %{buildroot}%{_sharedstatedir}/forge

cp inventories/inventory %{buildroot}%{_sysconfdir}/%{name}/inventory
cp -r src %{buildroot}%{_datadir}/%{name}
cp -r development %{buildroot}%{_datadir}/%{name}
cp -r %{name} %{buildroot}%{_bindir}/%{name}
cp -r forge %{buildroot}%{_bindir}/forge
cp -r build/collections/%{name} %{buildroot}%{_datadir}/%{name}/collections
cp -r build/collections/forge %{buildroot}%{_datadir}/forge/collections


%files
%{_bindir}/%{name}
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/collections
%{_datadir}/%{name}/src
%config(noreplace) %{_sysconfdir}/%{name}
%{_sharedstatedir}/%{name}
%{_localstatedir}/log/%{name}

%files forge
%{_bindir}/forge
%{_datadir}/%{name}/development
%{_datadir}/forge/collections
%{_sharedstatedir}/forge


%changelog
* Tue Dec 01 2026 Shimon Shtein - 3.4.0-3
- Add the forge development CLI as an optional subpackage

* Fri Nov 27 2026 Evgeni Golov - 3.4.0-2
- Add Recommends on iproute

* Wed Nov 25 2026 Evgeni Golov - 3.4.0-1
- Release foremanctl 3.4.0

* Wed Nov 18 2026 Leos Stejskal <lstejska@redhat.com> - 3.3.5-3
- Add Recommends on policycoreutils-python-utils

* Tue Nov 17 2026 amol patil <amolpati@redhat.com> - 3.3.5-2
- Recommend bash-completion and python3-argcomplete

* Tue Oct 27 2026 Evgeni Golov - 3.3.5-1
- Release foremanctl 3.3.5

* Wed Oct 21 2026 Evgeni Golov - 3.3.4-1
- Release foremanctl 3.3.4

* Wed Oct 14 2026 Evgeni Golov - 3.3.3-1
- Release foremanctl 3.3.3

* Thu Oct 08 2026 akumari <akumari@redhat.com> - 3.3.2-1
- Release foremanctl 3.3.2

* Thu Oct 01 2026 Shubham Ganar <shubhamsg123m@gmail.com> - 3.3.1-2
- Disable collection warnings on ansible version mismatch

* Thu Sep 24 2026 Arvind Jangir <arvindjangirlpu@gmail.com> - 3.3.1-1
- Release foremanctl 3.3.1

* Thu Sep 17 2026 Evgeni Golov - 3.2.0-3
- Add Recommends on foreman-fapolicyd

* Fri Sep 11 2026 Samir Jha <samirjha1525@gmail.com> - 3.2.0-2
- Add Recommends on postgresql

* Wed Sep 09 2026 Leos Stejskal <lstejska@redhat.com> - 3.2.0-1
- Release foremanctl 3.2.0

* Mon Sep 07 2026 Evgeni Golov - 3.1.0-2
- Add Recommends on openssl

* Thu Aug 27 2026 Leos Stejskal <lstejska@redhat.com> - 3.1.0-1
- Release foremanctl 3.1.0

* Fri Aug 14 2026 Arvind Jangir <arvindjangirlpu@gmail.com> - 3.0.0-1
- Release foremanctl 3.0.0

* Wed Jul 29 2026 Zach Huntington-Meath <zhunting@redhat.com> - 2.3.0-4
- Rebuild for EL10

* Wed Jul 22 2026 Arvind Jangir <ajangir@redhat.com> 2.3.0-3
- Add proxy inventory group

* Thu Jun 25 2026 Stejskal Leos - 2.3.0-2
- Add skopeo to the Recommends list

* Mon Jun 08 2026 Evgeni Golov - 2.3.0-1
- Release foremanctl 2.3.0

* Thu May 21 2026 Evgeni Golov - 2.2.0-1
- Release foremanctl 2.2.0

* Tue May 05 2026 Evgeni Golov - 2.1.0-1
- Release foremanctl 2.1.0

* Wed Apr 15 2026 Evgeni Golov - 2.0.0-1
- Release foremanctl 2.0.0

* Mon Mar 16 2026 Evgeni Golov - 1.2.0-1
- Release foremanctl 1.2.0

* Fri Mar 13 2026 Evgeni Golov - 1.1.0-2
- Use Obsah built with Python 3.12

* Fri Jan 09 2026 Evgeni Golov - 1.1.0-1
- Release foremanctl 1.1.0

* Mon Dec 01 2025 Evgeni Golov - 1.0.0-2
- spec with a folder for logging

* Tue Oct 07 2025 akumari <akumari@redhat.com> 1.0.0-1
Initial packaging of foremanctl

