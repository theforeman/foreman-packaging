# template: hammer_plugin
%global gem_name hammer_cli_foreman_bootdisk
%global plugin_name foreman_bootdisk

%global hammer_confdir %{_sysconfdir}/hammer

Name: rubygem-%{gem_name}
Version: 1.0.0
Release: 1%{?foremandist}%{?dist}
Summary: Foreman boot disk commands for Hammer
License: GPLv3+
URL: https://github.com/theforeman/hammer_cli_foreman_bootdisk
Source0: https://rubygems.org/gems/%{gem_name}-%{version}.gem

# start specfile generated dependencies
Requires: ruby >= 3.0
Requires: ruby < 4
BuildRequires: ruby >= 3.0
BuildRequires: ruby < 4
BuildRequires: rubygems-devel
BuildArch: noarch
Provides: hammer-cli-plugin-%{plugin_name} = %{version}
# end specfile generated dependencies

%description
Foreman boot disk commands for Hammer CLI.


%package doc
Summary: Documentation for %{name}
Requires: %{name} = %{version}-%{release}
BuildArch: noarch

%description doc
Documentation for %{name}.

%prep
%setup -q -n  %{gem_name}-%{version}

%build
# Create the gem as gem install only works on a gem file
gem build ../%{gem_name}-%{version}.gemspec

# %%gem_install compiles any C extensions and installs the gem into ./%%gem_dir
# by default, so that we can move it into the buildroot in %%install
%gem_install

%install
mkdir -p %{buildroot}%{gem_dir}
cp -a .%{gem_dir}/* \
        %{buildroot}%{gem_dir}/

mkdir -p %{buildroot}%{hammer_confdir}/cli.modules.d
install -m 0644 .%{gem_instdir}/config/%{plugin_name}.yml \
                %{buildroot}%{hammer_confdir}/cli.modules.d/%{plugin_name}.yml

%files
%dir %{gem_instdir}
%license %{gem_instdir}/LICENSE
%{gem_libdir}
%{gem_instdir}/locale
%exclude %{gem_cache}
%{gem_spec}
%config(noreplace) %{hammer_confdir}/cli.modules.d/%{plugin_name}.yml

%files doc
%doc %{gem_docdir}
%doc %{gem_instdir}/README.md
%doc %{gem_instdir}/config

%changelog
* Wed Dec 30 04:15:07 UTC 2026 Foreman Packaging Automation <packaging@theforeman.org> - 1.0.0-1
- Update to 1.0.0

* Wed Jul 29 2026 Zach Huntington-Meath <zhunting@redhat.com> - 0.4.3-2
- Rebuild for EL10

* Mon May 25 2026 Ondřej Gajdušek <ogajduse@redhat.com> - 0.4.3-1
- Update to 0.4.3

* Mon Oct 27 2025 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.2-1
- Update to 0.4.2

* Mon Jun 16 2025 Evgeni Golov 0.4.1-2
- Update based on latest template

* Sun Apr 07 2024 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.1-1
- Update to 0.4.1

* Mon Jan 08 2024 Foreman Packaging Automation <packaging@theforeman.org> - 0.4.0-1
- Update to 0.4.0

* Wed Oct 19 2022 Evgeni Golov 0.3.0-3
- Regenerate spec based on latest template

* Tue Apr 06 2021 Eric D. Helms <ericdhelms@gmail.com> - 0.3.0-2
- Rebuild plugins for Ruby 2.7

* Tue Jul 02 2019 Lukas Zapletal <lzap+rpm@redhat.com> - 0.3.0-1
- Upstream version 0.3.0

* Fri Sep 07 2018 Eric D. Helms <ericdhelms@gmail.com> - 0.1.3-7
- Rebuild for Rails 5.2 and Ruby 2.5

* Tue Jan 09 2018 Eric D. Helms <ericdhelms@gmail.com> 0.1.3-6
- Bump releases for base foreman plugins packages (ericdhelms@gmail.com)
- Use HTTPS URLs for github and rubygems (ewoud@kohlvanwijngaarden.nl)

* Wed May 04 2016 Dominic Cleal <dominic@cleal.org> 0.1.3-5
- Use gem_install macro (dominic@cleal.org)

* Thu Dec 24 2015 Dominic Cleal <dcleal@redhat.com> 0.1.3-4
- Replace ruby(abi) for ruby22 rebuild (dcleal@redhat.com)

* Wed Aug 26 2015 Dominic Cleal <dcleal@redhat.com> 0.1.3-3
- Converted to tfm SCL (dcleal@redhat.com)

* Tue Jul 28 2015 Dominic Cleal <dcleal@redhat.com> 0.1.3-2
- fixes #8979 - convert hammer packages to SCL (dcleal@redhat.com)

* Mon Jun 01 2015 Dominic Cleal <dcleal@redhat.com> 0.1.3-1
- Update hammer_cli_foreman_bootdisk to 0.1.3 (dcleal@redhat.com)

* Wed Nov 05 2014 Dominic Cleal <dcleal@redhat.com> 0.1.2-1
- new package built with tito
