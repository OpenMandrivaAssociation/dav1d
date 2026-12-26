%define major 7
%define libname %mklibname %{name}
%define devel %mklibname %{name} -d

%ifarch %{x86_64}
%global optflags %{optflags} -O3
%endif

%global	_disable_lto 1
#define snapshot 20220112

Summary:	AV1 cross-platform Decoder
Name:		dav1d
Version:	1.6.0
Release:	%{?snapshot:0.%{snapshot}.}1
License:	BSD-2-Clause
Group:		System/Libraries
Url:		https://code.videolan.org/videolan/dav1d
%if 0%{?snapshot:1}
Source0:	https://code.videolan.org/videolan/dav1d/-/archive/master/dav1d-master.tar.bz2#/dav1d-%{snapshot}.tar.gz
%else
Source0:	https://code.videolan.org/videolan/dav1d/-/archive/%{version}/%{name}-%{version}.tar.gz
%endif
BuildRequires:	doxygen
BuildRequires:	meson >= 0.54.0
%ifarch %{ix86} %{x86_64}
BuildRequires:	nasm
%endif
BuildRequires:	ninja
BuildRequires:	pkgconfig(libxxhash)

%description
dav1d is a new AV1 cross-platform Decoder, open-source, and focused on speed and correctness.

%files
%license COPYING
%doc CONTRIBUTING.md README.md THANKS.md NEWS
%{_bindir}/%{name}

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Library files for dav1d
Group:		System/Libraries

%description -n %{libname}
Library files for dav1d, the AV1 cross-platform Decoder.


%files -n %{libname}
%{_libdir}/libdav1d.so.%{major}*

#-----------------------------------------------------------------------------

%package -n %{devel}
Summary:	Development files for dav1d
Group:		Development/C
Requires:	%{libname} = %{EVRD}

%description -n %{devel}
Development files for dav1d, the AV1 cross-platform Decoder.

%files -n %{devel}
%{_includedir}/%{name}/
%{_libdir}/libdav1d.so
%{_libdir}/pkgconfig/%{name}.pc

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{name}-%{?snapshot:master}%{!?snapshot:%{version}}


%build
%meson -Denable_asm=true
%ninja -C build


%install
%ninja_install -C build
