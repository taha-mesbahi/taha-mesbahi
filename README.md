<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Taha Mesbahi. Loose shapes are sorted, built into one block, then run as a steady line: understand, design, build, run.">
</picture>

<a href="https://taha-mesbahi.github.io/taha-portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/portfolio-dark.svg"><img src="assets/portfolio-light.svg" height="50" alt="Portfolio"></picture></a>&nbsp;
<a href="https://taha-mesbahi.github.io/qufla/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/try-qufla-dark.svg"><img src="assets/try-qufla-light.svg" height="50" alt="Try Qufla"></picture></a>&nbsp;
<a href="https://www.linkedin.com/in/tahamesbahi/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/linkedin-dark.svg"><img src="assets/linkedin-light.svg" height="50" alt="LinkedIn"></picture></a>

I'm a software engineer in Montpellier, France. I start from the business problem, design the system, write the code and look after it in production.

Today I lead the engineering of point-of-sale software at IDEA Informatique. I graduated from INSA Rouen Normandie in 2026.

## In production

<a href="https://taha-mesbahi.github.io/taha-portfolio/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/work-dark.svg">
    <img src="assets/work-light.svg" width="100%" alt="Three results: 35 years of business software made compliant with NF525, the French fiscal standard. More than 40 fast-food restaurants equipped in France. 80% fewer errors in an electric motor plant.">
  </picture>
</a>

- **IDEA Informatique**, since October 2026. Lead software engineer and technical product owner: point-of-sale software, French fiscal rules and monitoring.
- **Foodeo**, 2025 to 2026. One system for restaurants: Android tills, order kiosks, kitchen screens and food safety sensors.
- **Ampere, Renault Group**, 2023 to 2025. Apprentice in an electric motor plant: a stock management web app and live production dashboards.

I mostly write Rust, TypeScript, Kotlin, Swift, Python and SQL.

## Open source

### [Qufla](https://github.com/taha-mesbahi/qufla)

An app that encrypts a file before you send it. The other person opens it in a browser, with nothing to install.

<a href="https://taha-mesbahi.github.io/qufla/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/qufla-dark.svg">
    <img src="assets/qufla-light.svg" width="100%" alt="The pieces of a file go into an eight-pointed star, which closes on them. Locking 1 GiB takes 0.56 seconds, where age takes 1.09.">
  </picture>
</a>

It is written in Rust on the open [age](https://age-encryption.org) format, so other programs can open its files too. The [measurements](https://github.com/taha-mesbahi/qufla#speed) are public, and no outside expert has reviewed the code yet. [Try it in your browser](https://taha-mesbahi.github.io/qufla/).

### [Ronde](https://github.com/taha-mesbahi/ronde)

A free antivirus for the Mac. It looks for viruses, ransomware and spyware, then says in plain words what to do.

<a href="https://taha-mesbahi.github.io/ronde/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/ronde-dark.svg">
    <img src="assets/ronde-light.svg" width="100%" alt="A lamp walks past every file of a folder, and the bad one is shut in. Reading 546 MB takes 1.6 seconds with every core, where ClamAV takes 43.8 with one.">
  </picture>
</a>

It is written in Rust. Engines find, fixed rules decide, and an AI on your own Mac can only explain. The [measurements](https://github.com/taha-mesbahi/ronde#measured) are public, and so is [what it cannot do](https://github.com/taha-mesbahi/ronde#what-it-cannot-do). No independent laboratory has tested it yet.

### [Keras](https://github.com/keras-team/keras-mlx/pull/240)

A fix merged into Keras, the deep learning library, for models that run on Apple chips.

<a href="https://github.com/keras-team/keras-mlx/pull/240">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/keras-dark.svg">
    <img src="assets/keras-light.svg" width="100%" alt="Before the fix, the gradient stopped at a layer that inverts a matrix and training failed. With the fix, it goes all the way back and the model learns.">
  </picture>
</a>

With the MLX backend, a model that inverts a matrix could not be trained: `fit` stopped with an error. I [reported the bug](https://github.com/keras-team/keras-mlx/issues/235), then sent [the fix and its tests](https://github.com/keras-team/keras-mlx/pull/240), which cover single matrices, batches and `vmap`.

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

## Say hello

I'm on [LinkedIn](https://www.linkedin.com/in/tahamesbahi/), and the rest of my work is on my [portfolio](https://taha-mesbahi.github.io/taha-portfolio/). I speak French, English and Arabic.
