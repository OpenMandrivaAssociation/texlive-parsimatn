%global tl_name parsimatn
%global tl_revision 70775

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.2
Release:	%{tl_revision}.1
Summary:	Contemporary Persian font for scientific and formal writings
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/parsimatn
License:	ofl
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/parsimatn.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/parsimatn.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This Persian font is suitable for official and scientific writings. All
Persian and Arabic letters and numbers are designed by the author.
During the design process, attention has been paid to the fact that, in
addition to being new and innovative, the letters be familiar to the
average Persian/Arabic viewer.

