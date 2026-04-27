Name:           isl
Version:        0.27
Release:        1%{?dist}

Summary:        A library for manipulating sets of integer numbers and polynomials
Summary(ru):    Библиотека для работы с наборами целых чисел и многочленами

License:        MIT
Source0:        https://libisl.sourceforge.io/isl-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
ISL (Integer Set Library) provides a set of tools for manipulating sets of
integer points and related objects such as polynomials. It is widely used in
program analysis and optimization toolchains, including compilers.

%description -l ru
ISL (Integer Set Library) предоставляет набор инструментов для работы с
множествами целочисленных точек и связанными объектами (например, многочленами).
Библиотека используется в анализе и оптимизации программ, включая компиляторы.

%package devel
Summary:        Development files for the ISL library
Summary(ru):    Файлы для разработки приложений с использованием ISL
Requires:       isl%{?_isa} == %{version}-%{release}
Requires:       gmp-devel%{?_isa}

%description -n %{name}-devel
This subpackage contains headers, pkg-config metadata, and development symlinks
required to build software that uses ISL.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, данные pkg-config и ссылки для разработки,
необходимые для сборки программ, использующих ISL.

%prep
%setup -q

%build
%niceos_build_begin

./configure \
    --prefix=/usr \
    --disable-static \
    --docdir=%{_docdir}/%{name}-%{version}

%make

%niceos_build_end

%install
%niceos_install_begin

%make DESTDIR=%{buildroot} install

install -vd %{buildroot}%{_docdir}/%{name}-%{version}
install -m644 doc/{CodingStyle,manual.pdf,SubmittingPatches,user.pod} \
    %{buildroot}%{_docdir}/%{name}-%{version}

# RU: Перемещаем файл автозагрузки GDB в стандартный путь auto-load.
# EN: Move GDB auto-load script into the standard auto-load location.
mkdir -pv %{buildroot}%{_datadir}/gdb/auto-load/usr/lib
mv -v %{buildroot}%{_libdir}/libisl*gdb.py %{buildroot}%{_datadir}/gdb/auto-load/usr/lib

%niceos_install_end

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_libdir}/libisl.so.*
%{_datadir}/gdb/auto-load/usr/lib/libisl.so.23.4.0-gdb.py

%files devel
%{_includedir}/*
%{_libdir}/libisl.so
%{_libdir}/pkgconfig/isl.pc
%{_docdir}/%{name}-%{version}/*

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 0.27-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
