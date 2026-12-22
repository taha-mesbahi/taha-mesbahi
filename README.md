<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Taha Mesbahi. Loose shapes are sorted, built into one block, then run as a steady line: understand, design, build, run.">
</picture>

I'm a software engineer in Montpellier, France. I start from the business problem, design the system, write the code and look after it in production.

Today I lead the engineering of point-of-sale software at IDEA Informatique. I graduated from INSA Rouen Normandie in 2026.

## Open source

### [Silex](https://github.com/taha-mesbahi/silex)

A local AI engine for Apple Silicon Macs, written from scratch in Rust and Metal.

<a href="https://github.com/taha-mesbahi/silex">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/silex-dark.svg">
    <img src="assets/silex-light.svg" width="100%" alt="Silex runs a 30B model in 6.2 GiB instead of 16.3 by keeping 43 of 128 experts loaded, at 27 tokens per second instead of 113.">
  </picture>
</a>

It can run a 30B model in 6.2 GiB of memory instead of 16.3. That costs speed, and the [raw measurements](https://github.com/taha-mesbahi/silex/tree/main/benchmarks/v0.4) say how much. They also show where MLX-LM is faster.

### [Before You Ship](https://github.com/taha-mesbahi/before-you-ship)

A strict release gate for developers and their coding agents.

<a href="https://github.com/taha-mesbahi/before-you-ship">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/before-you-ship-dark.svg">
    <img src="assets/before-you-ship-light.svg" width="100%" alt="A failed check and an unverified check both stop at the gate. The release is cleared only when every check is proved.">
  </picture>
</a>

It turns [20 public failures](https://github.com/taha-mesbahi/before-you-ship#the-cards) into checks, from GitLab's empty backups to the CrowdStrike update. What could not be checked is not a pass.

### [BitBridge](https://github.com/taha-mesbahi/bitbridge)

A Mac installer that opens BitLocker drives in Finder.

<a href="https://github.com/taha-mesbahi/bitbridge">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bitbridge-dark.svg">
    <img src="assets/bitbridge-light.svg" width="100%" alt="A BitLocker drive is unlocked and its files cross a bridge to the Mac Finder, in one direction only.">
  </picture>
</a>

It is built on [anylinuxfs](https://github.com/nohajc/anylinuxfs). It reads the drive and never writes to it, and the recovery key stays in the macOS Keychain.

## Work

- **IDEA Informatique**, since October 2026. Lead software engineer and technical product owner: point-of-sale software, French fiscal rules and monitoring.
- **Foodeo**, 2025 to 2026. One system for restaurants: Android tills, order kiosks, kitchen screens and food safety sensors.
- **Ampere, Renault Group**, 2023 to 2025. Apprentice in an electric motor plant: a stock management web app and live production dashboards.

I mostly write Rust, TypeScript, Kotlin, Swift, Python and SQL.

## Say hello

I'm on [LinkedIn](https://www.linkedin.com/in/tahamesbahi/). I speak French, English and Arabic.
