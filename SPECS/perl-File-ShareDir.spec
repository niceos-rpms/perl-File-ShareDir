Name:           perl-File-ShareDir
Version:        1.118
Release:        1%{?dist}

Summary:        Utilities for working with shared directories in Perl
Summary(ru):    Утилиты для работы с общими директориями в Perl

License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/File::ShareDir
Source0:        https://cpan.metacpan.org/authors/id/R/RE/REHSACK/File-ShareDir-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(Class::Inspector) >= 1.36
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(File::ShareDir::Install) >= 0.14

Requires:       perl
Requires:       perl(:MODULE_COMPAT_%(eval "`perl -V:version`"; echo $version))
Requires:       perl(Class::Inspector) >= 1.36
Requires:       perl(File::ShareDir::Install) >= 0.14

%description
File::ShareDir provides a simple, consistent way to locate "share" directories
installed by Perl distributions. It allows applications and modules to find and
use non-code resource files that were installed alongside Perl modules.

%description -l ru
File::ShareDir предоставляет удобный способ доступа к общим файлам, которые
распространяются вместе с Perl-модулями. Он позволяет находить и использовать
файлы, установленные в share-директориях, упрощая управление ресурсами в
Perl-приложениях.

%prep
%autosetup -n File-ShareDir-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes
%license LICENSE

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.118-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
