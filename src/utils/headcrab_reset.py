"""Bash script behind Health -> r3set-crab: removes Headcrab and SLSsteam, keeps the SLSsteam config.

Replaces upstream reset2vanilla.sh, which runs under `set -eu` and aborts on its first
`rm` of a marker file that current Headcrab no longer creates, leaving Steam patched.
Every step here tolerates missing files, so one absent file never stops the rest.
"""

RESET2VANILLA_SCRIPT = r'''
echo "Headcrab / SLSsteam uninstaller"

for dir in "$HOME/.var/app/com.valvesoftware.Steam/.steam/steam" "$HOME/.steam/steam"; do
    [ -d "$dir" ] || continue
    echo "Restoring the Steam client in $dir"
    # steam.sh is Headcrab's patched launcher (mode 555); Steam extracts a stock one on its next start.
    rm -f "$dir/steam.sh" "$dir/client.sh" "$dir/steam.cfg" \
          "$dir/.steam-disable-steamrt64-client" "$dir/.steam-enable-steamrt64-client" \
          "$dir/ubuntu12_32/libXtst.so.6"
done

echo "Removing SLSsteam and Headcrab files (config.yaml and plugins in ~/.config/SLSsteam are kept)"
rm -rf "$HOME/.local/share/SLSsteam" \
       "$HOME/.var/app/com.valvesoftware.Steam/.local/share/SLSsteam" \
       "$HOME/.headcrab"
rm -f "$HOME/.local/share/applications/headcrab.desktop" \
      "$HOME/.local/share/icons/hicolor/48x48/apps/headcrab.png"

# Older Bazzite installs replaced /usr/local/bin/steam; ujust update restores the stock one.
if [ -r /etc/os-release ] && grep -q '^ID=bazzite' /etc/os-release; then
    for f in steam steam.save bazzite-steam; do
        [ -e "/usr/local/bin/$f" ] && sudo rm -f "/usr/local/bin/$f"
    done
    ujust update
fi

echo "Restoring the stock Steam launcher"
if [ -d "$HOME/.var/app/com.valvesoftware.Steam/.steam/steam" ]; then
    flatpak run com.valvesoftware.Steam -exitsteam
else
    steam -exitsteam
fi
echo "Headcrab and SLSsteam removed."
'''
