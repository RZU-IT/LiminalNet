# Validation — 0.1.0-beta.2

Updated on 2026-12-02. These results describe this build, not a guarantee of defect-free operation.

## Beta 2 — Windows and Ubuntu VMs

Source-screen mouse targets assumed fixed rows, but wrapped paths and filters moved their labels. Beta 2 keeps source summaries on fixed rows. Input dialogs still allow editing the complete values. The layout regression checks 80, 120 and 160 columns; native console tests also use long paths.

- Ubuntu 24.04.5, kernel 6.8.0-147-generic, QEMU/KVM: package installation, capture/recording/replay, PCAP/PCAPNG imports, errors, alerts, terminal lifecycle and mouse controls passed. Actual traffic stopped under IP and dedicated-cgroup application rules and resumed after removal. Application blocking was also exercised through the TUI.
- Windows 11 Home 25H2, build 26200.8037, VirtualBox 7.2.22 with Npcap: package installation, capture/recording/replay, import/error checks, configuration recovery, alerts and startup registration passed. The native console suite passed 37 checks, including settings navigation, source mouse controls, favorites, sorting and welcome behavior. The broader initial Windows suite passed 32 interface checkpoints.
- Windows firewall tests use an actual persistent HTTP client and a separate WSL peer. Program rules were exercised through CLI and TUI; an unrelated control executable remained allowed. IP rules stopped both clients. Removing rules restored traffic; cleanup was checked against OS policy.
- Actual Windows and XFCE logins started the application. After disabling autostart, the next login left it stopped. Native guest desktop screenshots were retained locally. Console-buffer/PTY records are identified separately from those screenshots.
- Rust formatting and Clippy passed. All ten unit tests passed in the Windows VM, including live capture. The nine default Linux tests passed, followed by the privileged capture test in an isolated WSL network namespace; separate full-VM capture tests passed as well.

These are specific Windows/Ubuntu VM configurations, not universal platform coverage. Test profiles, packet fixtures and raw machine evidence stay outside the release assets.

## Ubuntu VM recheck — 2026-12-02

The Beta 1 Debian package passed a new run in Ubuntu 24.04.5, kernel 6.8.0-147-generic, using a separate QEMU/KVM overlay of the existing test VM.

- Package installation, real capture of 40 loopback packets and matching recording/replay passed.
- PCAP/PCAPNG imports, filtering and failure cases, live alerts, isolated autostart registration and terminal lifecycle passed.
- IP and application blocking stopped real traffic in isolated network namespaces; removing the rules restored it.
- All 34 terminal feature checkpoints passed, covering themes, custom colors, language, settings, databases, blacklist, search, favorites, sorting, details, notification delivery, mouse activation and the GitHub launcher through a test spy.

This run did not repeat desktop-login autostart or native Windows tests. The available Windows template is under maintenance; no new Windows VM result is claimed. No application code or release binaries changed.

## Beta 1 — 2026-11-15

- Locked Windows/Linux release builds, formatting and Clippy passed. Nine Linux tests passed; the privileged live-capture unit test was skipped in that invocation.
- Fresh Windows ZIP extraction and isolated installation passed. An extracted Ubuntu Debian package also passed a real loopback capture under WSL2. Each captured 40 synthetic local packets; PCAP recording and replay matched packet and byte totals.
- PCAP/PCAPNG fixtures and failure regression checks passed against the extracted Windows and Linux packages. The Linux archive installer was exercised with isolated user-data and executable directories.
- Windows version metadata reports `0.1.0-beta.1` and the prerelease flag. Package dependencies were inspected. Release binaries were rebuilt with source-path remapping; no private home-directory paths, GitHub token patterns or private-key headers were found by the targeted binary scan.
- Native Windows elevated firewall checks were completed on 2026-11-16. Linux limits are listed below. Test captures and isolated settings are not included in release assets.

## Ubuntu desktop VM — 2026-11-16

The published Ubuntu AMD64 Debian package was installed with dpkg in a complete Ubuntu 24.04.5 VM, kernel 6.8.0-147-generic, with LightDM and XFCE. This VM runs its own kernel; these results do not come from WSL's kernel.

- Real loopback capture recorded 40 packets; recording and replay totals matched. Capture/import regressions, live alerts, terminal lifecycle and isolated autostart registration passed.
- In guarded network namespaces, IP blocking stopped real ping traffic and application blocking stopped a real HTTP client in its dedicated cgroup. Removing the rules restored traffic. Temporary rules and cgroups were absent at cleanup.
- All 34 terminal feature checkpoints passed, including settings, themes, custom colors, database/blacklist loading, filters, details, favorites, notification/webhook delivery and the Git launcher URL. The Git URL uses a test spy in this suite.
- An actual XFCE login launched the packaged application as the test user and began capture with guest-only capture capabilities. Disabling autostart and opening a new XFCE session left the application stopped. A real screenshot of that desktop session was saved locally.

The guest uses a virtual display and virtual network. This validates that Ubuntu/XFCE setup, not physical Raspberry Pi hardware, every distribution, every terminal or a physical GPU. No host firewall or login configuration was changed.

## Environments

- Native Windows x86-64 with the existing Npcap runtime. Executables were cross-compiled in WSL and executed on Windows, including real packet capture and an interactive terminal session.
- Ubuntu 24.04.4 under WSL2, kernel 6.18.33.2-microsoft-standard-WSL2. Linux artifacts target Ubuntu 24.04 x86-64; compatibility with other distributions has not been established.
- Ubuntu 24.04.5 x86-64 in QEMU/KVM, kernel 6.8.0-147-generic, LightDM/XFCE with a virtual display.
- Rust 1.100.0, locked Cargo dependencies. Linux build cache resides on the WSL filesystem.

## Passed checks

- Formatting and Clippy across all targets with warnings rejected; release builds for Linux and Windows.
- Ten tests on native Windows and ten under privileged WSL: Ethernet/raw IPv4/IPv6 and ARP parsing, truncated input, accounting, process correlation against an actual TCP listener, embedded geographic databases, firewall identifier/input validation, local webhook delivery, and real loopback capture with pause/resume.
- Packaged executables on both platforms: independently generated PCAP and PCAPNG input with known byte/packet totals, BPF filtering, invalid filter errors, corrupt/unsupported capture errors, protection against overwriting recordings, preservation of invalid configuration files.
- Real capture/export/import round trip with six ICMP packets and matching totals.
- Native Windows interactive terminal: welcome, adapter selection, capture, pause, inspection, stop confirmation, return to sources and clean exit.
- WSL pseudo-terminal lifecycle and terminal restoration; imported connection details and an explicit local ping latency probe.
- WSL live alerts: bits/s, bytes/s and packets/s thresholds, favorites and CIDR blacklist matches.
- Autostart registration and removal on Windows and Linux using isolated configuration/startup directories. The isolated registration tests did not change the host login startup; a separate real login test passed in the Ubuntu VM.
- Linux IP blocking and removal in an isolated network namespace: baseline ping succeeds, blocked ping fails, restored ping succeeds. No host firewall policy was changed.
- Visual review of rendered terminal cells and native terminal output, including graph background, time labels, panel alignment and ASCII branding.
- Windows executable icon and version metadata; Linux archive permissions and Debian package construction.

## Boundaries and remaining validation

- Native Windows elevated integration passed on 2026-11-16: a persistent test application reached a separate HTTP peer, CLI and TUI application rules stopped its traffic, the control executable remained allowed, and removing each rule restored traffic. IP blocking and restoration also passed. Temporary rules were removed and cleanup was verified. Administrator rights remain required.
- This WSL kernel has CONFIG_NFT_SOCKET disabled. Linux application blocking is explicitly unavailable here and was not marked passed. The same package passed application blocking in the Ubuntu VM with nftables socket/cgroup v2 support and a dedicated application cgroup. Shared cgroups are rejected. Linux firewall rules are runtime rules, not reboot-persistent policy.
- The Ubuntu/XFCE desktop/login checks passed in the full VM. Other distributions, physical hardware and prolonged high-throughput capture remain outside the completed acceptance scope. WSL alone does not establish these results.
- UI localization covers French and English catalogs; some technical diagnostics remain English. Additional languages are not shipped.
- Notifications are in-application history, optional terminal bell and optional webhook. Native desktop notification delivery is not implemented.
- Terminal graph resolution depends on available cells; the history window is 30 seconds. Service names are port-based inference, and socket-to-process correlation can legitimately be unknown or ambiguous.
- Custom databases, mouse controls and user palettes were exercised in the tested Windows and Ubuntu VMs. This does not cover every input, terminal or DNS environment. No claim of complete Sniffnet feature parity is made.
- The community license is a development draft. Its resale restriction is intentional and means it is not an OSI-approved open-source license. Public release should include legal review.

## Reproduction

Native Windows installation checked again on 2026-11-15: installed launcher/core, screen rendering, experimental notice and GitHub link. Real loopback capture recorded 40 test packets; replay matched packet and byte totals. PCAP/PCAPNG import and error regression checks passed against the installed executable. Isolated settings and synthetic local traffic only; firewall and login-startup state were unchanged.

See tests/ for regression scripts and packaging/ for reproducible build scripts. Capture tests require libpcap/Npcap and suitable capture permissions. Run firewall integration only in the guarded isolated namespace script or on a deliberately prepared test machine. Inspect README.md for commands, platform requirements and operational limits.
