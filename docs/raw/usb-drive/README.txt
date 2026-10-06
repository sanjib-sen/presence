Cognitum Seed
=============
A hardware root of trust for AI — identity, memory, and provenance
in a device that fits in your pocket.

Quick Start
-----------
  1. Plug the Cognitum Seed into your computer via USB-C
  2. Open the interactive guide:
       Windows:  Double-click launch.bat (or open guide.html)
       macOS:    Double-click launch.command
       Linux:    Run ./launch.sh
  3. Or go directly to: https://169.254.42.1:8443/guide

What Is This?
-------------
This USB drive is a read-only window into your Cognitum Seed device.
The Seed is the canonical source of truth — it holds your device
identity, witness chains, vector memory, and cryptographic keys.

Your computer connects to the Seed over USB Ethernet. The Seed
exposes a REST API and an MCP (Model Context Protocol) server that
AI tools like Claude can connect to directly.

Connecting AI Tools (MCP)
-------------------------
  Endpoint:   https://169.254.42.1:8443/mcp
  Protocol:   JSON-RPC 2.0 (MCP 2025-03-26)
  Tools:      114 tools across 21 groups
  Scopes:     minimal (18), default (24), full (114)

  See guide.html for Claude Desktop integration steps.

API Access
----------
  HTTPS:      https://169.254.42.1:8443/api/v1/status
  HTTP:       http://169.254.42.1/api/v1/status (USB only)
  SSH:        ssh genesis@169.254.42.1
  mDNS:       https://cognitum-cfe3.local:8443

  105+ REST endpoints covering identity, memory, sensors,
  witness chains, custody, firmware, and more.

Device: 7935e77c-d7dc-4a68-8dad-60cc8eae4682
Hostname: cognitum-cfe3

WiFi Setup (Optional)
---------------------
Connect your Cognitum Seed to WiFi for automatic updates
and remote access from anywhere on your network.

  Open the interactive guide for WiFi setup:
    https://169.254.42.1:8443/guide

  Or from a terminal (advanced):
    ssh genesis@169.254.42.1
    sudo nmcli device wifi connect "YOUR_NETWORK" password "YOUR_PASSWORD"

  Once connected, the Seed checks for updates automatically.

Automatic Updates
-----------------
When connected to the internet, the Cognitum Seed receives
secure firmware updates automatically from the Cognitum cloud.

  - Updates are cryptographically signed and verified
  - Your identity, keys, and data are never modified
  - No action required — updates happen in the background

  More info: https://cognitum.one/docs/updates

Files on This Drive
-------------------
  guide.html       Interactive guide with live API testing
  open.html        Quick launcher page
  STATUS.txt       Device identity and hardware details
  launch.bat       Windows launcher
  launch.sh        Linux launcher
  launch.command   macOS launcher
  README.txt       This file

Learn More
----------
  Website:    https://cognitum.one
  Docs:       https://cognitum.one/docs
  Source:     https://github.com/ruvnet/optimizer

Powered by Cognitum One
