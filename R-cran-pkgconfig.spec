%define		fversion	%(echo %{version} |tr r -)
%define		modulename	pkgconfig
%undefine	_debugsource_packages
Summary:	Private configuration for R packages
Name:		R-cran-%{modulename}
Version:	2.0.3
Release:	1
License:	MIT
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	7b9ca1d45d941238381cb55d13ff4d68
URL:		https://cran.r-project.org/package=%{modulename}
BuildRequires:	R

Requires:	R
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Private configuration for R packages.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
