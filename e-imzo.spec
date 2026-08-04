Name:           e-imzo
Version:        6.4.7
Release:        1%{?dist}
Summary:        E-IMZO Digital Signature Application

License:        Proprietary
URL:            https://e-imzo.uz
Source0:        E-IMZO-v6.4.7.tar.gz

Requires:       java-11-openjdk-headless

# Disable debug package since this is precompiled Java binaries
%define debug_package %{nil}

%description
E-IMZO is a digital signature application for Uzbekistan.

%prep
%setup -q -n E-IMZO

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}/opt/e-imzo
cp -a * %{buildroot}/opt/e-imzo/

mkdir -p %{buildroot}/usr/bin
cat <<EOF > %{buildroot}/usr/bin/e-imzo
#!/bin/bash
cd /opt/e-imzo
exec java -jar E-IMZO.jar
EOF
chmod +x %{buildroot}/usr/bin/e-imzo

%files
/opt/e-imzo/
/usr/bin/e-imzo

%changelog
* Tue Aug 04 2026 Amirbek <amirbek@example.com> - 6.4.7-1
- Initial RPM release
