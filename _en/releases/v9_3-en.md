# Release Notes

## April 2024 (version 9.3)

### Overview

The **April 14th, 2024** release of **DietPi v9.3** comes with an own DietPi APT repository, hosted at <https://dietpi.com/apt/>.

![Raspberry Pi 4 with daisies](https://dietpi.com/docs/assets/images/dietpi-release-v9_03.jpg){: width="800" height="600" loading="lazy"}

!!! cite "Pi 4B. *Photo by `StephanStS`, DietPi*"

### Enhancements

- **General** :octicons-arrow-right-16: We added an own APT repository at <https://dietpi.com/apt/> for own software and kernel/firmware builds. This simplifies updates for software packages like [Squeezelite](https://dietpi.com/docs/software/media/#squeezelite), [vaultwarden](https://dietpi.com/docs/software/cloud/#vaultwarden) and [Amiberry](https://dietpi.com/docs/software/gaming/#amiberry), and allows us to provide own up-to-date kernel and bootloader packages, applied via regular `apt upgrade`. A goal is also to become independent of some 3rd party repositories, which are regularly affected by network errors or provide package updates too infrequently.
- [**DietPi-Tools**](https://dietpi.com/docs/dietpi_tools/) | [**DietPi-Config**](https://dietpi.com/docs/dietpi_tools/system_configuration/#dietpi-config) :octicons-arrow-right-16: Removed the 3.5mm audio option on Raspberry Pi 5, as it does not have a 3.5mm jack. Additionally, the KMS graphics driver is enabled OOTB when HDMI audio is selected, as the `snd_bcm2835` driver does not work on Raspberry Pi 5. Many thanks to [@denguido](https://dietpi.com/forum/u/denguido){: class="nospellcheck"} for making us aware of this: <https://dietpi.com/forum/t/19760>
- [**DietPi-Software**](https://dietpi.com/docs/dietpi_tools/software_installation/#dietpi-software) | [**Mosquitto**](https://dietpi.com/docs/software/hardware_projects/#mosquitto) :octicons-arrow-right-16: The official APT repository added support for 64-bit ARM on Bookworm, which is now used for our installation.
- [**DietPi-Software**](https://dietpi.com/docs/dietpi_tools/software_installation/#dietpi-software) | **UnRAR** :octicons-arrow-right-16: Debian added `unrar` packages for RISC-V, which are now used for our installation.

### Bug fixes

- [**Raspberry Pi 5**](https://dietpi.com/docs/hardware/#raspberry-pi) :octicons-arrow-right-16: Fixed X11/desktop startup if KMS is enabled. Many thanks to [@denguido](https://dietpi.com/forum/u/denguido){: class="nospellcheck"} for reporting the issue and solution: <https://dietpi.com/forum/t/19760>
- [**DietPi-Software**](https://dietpi.com/docs/dietpi_tools/software_installation/#dietpi-software) | [**Logitech Media Server**](https://dietpi.com/docs/software/media/#lyrion-music-server) :octicons-arrow-right-16: Resolved an issue where the install failed due to a changed download URL. Many thanks to @JRK0469 for reporting this issue: <https://github.com/MichaIng/DietPi/issues/6992>

As always, many smaller code performance and stability improvements, visual and spelling fixes have been done, too much to list all of them here. Check out all code changes of this release on GitHub: <https://github.com/MichaIng/DietPi/pull/7016>

Source: [DietPi documentation](https://github.com/MichaIng/DietPi-Docs/blob/e2ba20a1b6f6fdf60c54bda74bb55bf2fdff8e8b/docs/releases/v9_3.md), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Links were adapted for this edition.
