# Conditional build:
%bcond_without	tests	# unit tests

%define		module	precis_i18n
Summary:	Internationalized Usernames and Passwords
Name:		python3-precis-i18n
Version:	1.1.2
Release:	1
License:	MIT
Group:		Libraries/Python
Source0:	https://pypi.debian.net/precis-i18n/precis_i18n-%{version}.tar.gz
# Source0-md5:	ac91c7fc12abc17547c2d52b5afa09f7
URL:		https://pypi.org/project/precis-i18n/
BuildRequires:	python3-modules >= 1:3.2
BuildRequires:	python3-setuptools
%if %{with tests}
#BuildRequires:	python3-
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The PRECIS framework makes internationalized user names and passwords
safer for use by applications. PRECIS profiles transform Unicode
strings into a canonical form, suitable for comparison.

%prep
%setup -q -n precis_i18n-%{version}

%build
%py3_build

%if %{with tests}
# use explicit plugins list for reliable builds (delete PYTEST_PLUGINS if empty)
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS= \
%{__python3} -m pytest test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md README.md
%dir %{py3_sitescriptdir}/%{module}
%{py3_sitescriptdir}/%{module}/*.py
%{py3_sitescriptdir}/%{module}/*.pyi
%{py3_sitescriptdir}/%{module}/*.typed
%{py3_sitescriptdir}/%{module}/__pycache__
%{py3_sitescriptdir}/%{module}-%{version}-py*.egg-info
