Name:           sbsigntools
Version:        0.9.5
Release:        1%{?dist}
Summary:        Tools for signing EFI images
Summary(ru):    Инструменты для подписи EFI-образов
License:        GPL-3.0-or-later
URL:            https://git.kernel.org/pub/scm/linux/kernel/git/jejb/sbsigntools.git
BuildArch:      x86_64

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Upstream-тарболлы не включают bunded ccan; этот архив предполагается подготовленным скриптом tools/scripts/generate-sbsigntools-tarball.sh.
# EN: Upstream tarballs do not include bundled ccan; this archive is expected to be prepared by tools/scripts/generate-sbsigntools-tarball.sh.
Source0:        %{name}-%{version}.tar.xz

# RU: Не тянуть ccan и не запускать git из autogen.sh — уже сделано generate-sbsigntools-tarball.sh (как в исходном spec).
# EN: Do not fetch ccan or run git from autogen.sh — already done by generate-sbsigntools-tarball.sh (as in the original spec).
Patch0:         %{name}-no-git.patch

BuildRequires:  binutils-devel
BuildRequires:  gnu-efi
BuildRequires:  help2man
BuildRequires:  openssl-devel
BuildRequires:  util-linux-devel

# RU: Опциональные зависимости для тестов оставлены без изменений (включаются только при with_check).
# EN: Optional test dependencies are kept unchanged (enabled only when with_check is set).
%if 0%{?with_check}
BuildRequires:  openssl
%endif

Requires:       openssl-libs
Requires:       util-linux-libs

%description
sbsigntools provides utilities for signing and verifying EFI binaries for use with UEFI Secure Boot.
It includes tools for attaching signatures, generating signature lists, signing, and verification.

%description -l ru
sbsigntools — набор утилит для подписи и проверки EFI-бинарников с использованием UEFI Secure Boot.
Включает инструменты для добавления подписей, создания списков подписей, подписи и проверки.

%prep
%autosetup -p1

%build
./autogen.sh
%configure
%make_build

%install
%make_install

%if 0%{?with_check}
%check
make check %{?_smp_mflags}
%endif

%files
%defattr(-,root,root,-)
%license COPYING LICENSE.GPLv3 lib/ccan/licenses/*
%doc AUTHORS ChangeLog
%{_bindir}/sbattach
%{_bindir}/sbkeysync
%{_bindir}/sbsiglist
%{_bindir}/sbsign
%{_bindir}/sbvarsign
%{_bindir}/sbverify
%{_mandir}/man1/sbattach.1.*
%{_mandir}/man1/sbkeysync.1.*
%{_mandir}/man1/sbsiglist.1.*
%{_mandir}/man1/sbsign.1.*
%{_mandir}/man1/sbvarsign.1.*
%{_mandir}/man1/sbverify.1.*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.9.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
