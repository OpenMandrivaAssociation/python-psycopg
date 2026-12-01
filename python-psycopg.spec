Name:		python-psycopg
Version:	3.3.4
Release:	1
Summary:	PostgreSQL database adapter for Python
License:	LGPL-3.0-only
Group:		Development/Python
URL:		https://psycopg.org/
Source0:	psycopg-3.3.4.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
PostgreSQL database adapter for Python.

%prep
%setup -q -n psycopg-3.3.4

%files
%license LICENSE.txt
%doc README.rst
%{python_sitelib}/psycopg
%{python_sitelib}/psycopg-3.3.4.dist-info
