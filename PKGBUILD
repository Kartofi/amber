pkgname=amber
pkgver=0.1.1
pkgrel=1
pkgdesc="Generate color themes from an image for waybar, rofi, swaync and hyprland"
arch=('any')
license=('MIT')
depends=('python' 'python-numpy' 'python-pillow')

package() {
  install -Dm755 "$startdir/main.py" "$pkgdir/usr/lib/amber/main.py"
  install -Dm644 "$startdir/color.py" "$pkgdir/usr/lib/amber/color.py"
  install -Dm644 "$startdir/colors.py" "$pkgdir/usr/lib/amber/colors.py"
  install -Dm644 "$startdir/files.py" "$pkgdir/usr/lib/amber/files.py"
  install -Dm644 "$startdir/formats.py" "$pkgdir/usr/lib/amber/formats.py"

  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/amber" <<'EOF'
#!/bin/sh
exec python /usr/lib/amber/main.py "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/amber"
}
