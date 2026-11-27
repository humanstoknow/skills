# Humans to know skills

Practical skills for people working with AI agents. Each skill is a folder containing procedural instructions in `SKILL.md` and any supporting references.

## Skills

- [Research Handoff](skills/research-handoff) gives a second agent the raw evidence to check a result. Try it on a 12-task coding benchmark where four timeouts change the winner.
- [Jev Workflow Design](skills/jev-workflow-design): find a useful role for TypeSafe AI’s Jev in your workflow, define its inputs and fallback, and compare it with your current approach.
- [System One Model Evaluation](skills/system-one-model-evaluation): compare Jev, suitable open decision models, and your current approach on the same bounded task before changing production routing.

## Muse Gadget SDK community recipes

These 43 device skills are derived from [Meta's open-source Muse Gadget SDK](https://github.com/facebookincubator/muse-gadget-sdk/tree/468e5ba629f988ad107ba472555a8b632faac0d3). Humans to Know added repository setup context and task-specific preparation and verification guidance. Each package retains its Apache-2.0 LICENSE and NOTICE, including the original source and modification notice.

These are community recipes, not official Meta, Muse or device-vendor integrations. The Muse app, SDK token and runtime connection are required; the repository does not supply a supported self-hosted Muse service.

Browse the [Muse Gadget SDK collection](https://www.humanstoknow.com/company/meta/collection/muse-gadget-sdk), or load an individual package:

- [HomePod mini Volume and Playback Control](skills/gadget-apple-homepod-mini)
- [Apple TV 4K Remote and App Control](skills/gadget-apple-tv-4k)
- [Brother IPP Printing and Job Status](skills/gadget-brother-printers)
- [Dyson HP04 Fan and Heating Control](skills/gadget-dyson-pure-hot-cool-hp04)
- [Elgato Key Light Brightness and Temperature](skills/gadget-elgato-key-light)
- [Epson IPP Printing and eSCL Scanning](skills/gadget-epson-printers)
- [ESPHome Entity Reading and Control](skills/gadget-esphome-devices)
- [ESPSomfy RTS Shade and Group Control](skills/gadget-espsomfy-rts)
- [Tuya eufy RoboVac Cleaning and Docking](skills/gadget-eufy-robovac-tuya)
- [Freebox Player Pop Media and Remote Control](skills/gadget-freebox-player-pop)
- [Google Cast Playback, Volume and Status](skills/gadget-google-cast)
- [Google Home Max Audio and Volume Control](skills/gadget-google-home-max)
- [Google Home Speaker Audio and Volume](skills/gadget-google-home-speaker)
- [Google Nest Audio Playback and Volume](skills/gadget-google-nest-audio)
- [Google Nest Hub Cast Media and Volume](skills/gadget-google-nest-hub)
- [Google Nest Hub Max Cast Media and Volume](skills/gadget-google-nest-hub-max)
- [Google Nest Mini and Home Mini Audio](skills/gadget-google-nest-mini)
- [Pixel Tablet Hub Mode Cast Playback](skills/gadget-google-pixel-tablet)
- [Google TV Streamer Media and Remote Control](skills/gadget-google-tv-streamer)
- [HP M254dw IPP Printing and Job Status](skills/gadget-hp-color-laserjet-pro-m254dw)
- [Roomba and Braava Cleaning and Docking](skills/gadget-irobot-roomba-braava)
- [LG webOS TV Apps, Inputs and Audio](skills/gadget-lg-webos-tvs)
- [Logitech Squeezebox Playback with Lyrion](skills/gadget-logitech-squeezebox)
- [Lutron Smart Bridge Light and Shade Control](skills/gadget-lutron-smart-bridges)
- [Meross Smart Plug Local Switching](skills/gadget-meross-smart-plugs)
- [Miele G 7566 Dishwasher Local Status](skills/gadget-miele-g7566-dishwasher)
- [Moonraker 3D Printer Status and Print Jobs](skills/gadget-moonraker-3d-printers)
- [Philips Hue Bridge Lights and Scenes](skills/gadget-philips-hue-bridges)
- [ratgdo v32 Garage Door Status and Control](skills/gadget-ratgdo-v32-garage-door)
- [Roborock Vacuum Local Cleaning and Docking](skills/gadget-roborock-vacuums)
- [Samsung Tizen TV Local Remote and Frame Art](skills/gadget-samsung-tizen-tvs)
- [Shelly Gen 4 Plug Switching and Power](skills/gadget-shelly-plugs)
- [Sonoff RF Bridge R2 Fixed-Code Actions](skills/gadget-sonoff-rf-bridge)
- [Sonos Playback, Volume and Speaker Groups](skills/gadget-sonos-speakers)
- [TP-Link Kasa EP10 Relay and LED Control](skills/gadget-tplink-kasa-ep10)
- [TP-Link Kasa EP25 Switching and Energy](skills/gadget-tplink-kasa-ep25)
- [Tuya Wi-Fi Device Mapped Local Control](skills/gadget-tuya-wifi-devices)
- [UniFi Network Console Read-Only Inventory](skills/gadget-unifi-network-consoles)
- [VELUX KLF200 Window and Blind Control](skills/gadget-velux-klf200)
- [VIZIO D40f-G9 SmartCast TV Control](skills/gadget-vizio-d40f-g9)
- [Wyze Existing RTSP Camera Capture](skills/gadget-wyze-rtsp-cameras)
- [Yi Existing yi-hack Snapshot and Stream Capture](skills/gadget-yi-hack-cameras)
- [Zigbee2MQTT Existing Gateway Device Control](skills/gadget-zigbee2mqtt-gateways)

## Use a skill

Open the skill folder and load it through your agent’s supported skill mechanism. Preserve its relative file structure so referenced examples remain available. Read the instructions and requirements before running any workflow.

[Humans to know](https://www.humanstoknow.com) helps people discover and reuse skills for AI agents.
