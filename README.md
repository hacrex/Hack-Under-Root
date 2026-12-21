# 🛡️ Hack-Under-Root: A Decade of Tech Evolution

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Blog](https://img.shields.io/badge/Blog-Blogger-orange.svg)](https://hackunderroot.blogspot.com/)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/hacrex/Hack-Under-Root/graphs/commit-activity)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Stars](https://img.shields.io/github/stars/hacrex/Hack-Under-Root?style=social)](https://github.com/hacrex/Hack-Under-Root/stargazers)

> **Archiving the past, documenting the present, and predicting the future of technology since 2013.**

---

## 📖 Project Overview

**Hack-Under-Root** is a comprehensive technology documentation project and digital archive. It serves as the backbone for the [Hack-Under-Root Blog](https://hackunderroot.blogspot.com/), a platform dedicated to exploring the intricate world of cybersecurity, the elegance of Linux, and the rapid evolution of Artificial Intelligence.

This repository contains over a decade of research notes, article drafts, and technical deep-dives, bridging the gap between foundational security concepts and modern DevSecOps practices.

---

## 🌐 About the Blog

Since its inception in **2013**, the Hack-Under-Root blog has been a go-to resource for security enthusiasts and developers. It doesn't just report news; it explains the **methodology** behind the technology.

*   **URL:** [https://hackunderroot.blogspot.com/](https://hackunderroot.blogspot.com/)
*   **Mission:** To democratize complex technical knowledge and provide a historical context to the modern tech stack.
*   **Audience:** Ethical Hackers, SysAdmins, DevOps Engineers, and AI Researchers.

---

## 🛠️ Topics Covered

The repository is organized into yearly archives, covering a vast spectrum of technologies:

| Category | Key Focus Areas |
| :--- | :--- |
| **🔐 Cybersecurity** | Ethical Hacking, Pentesting, Zero Trust, Threat Modeling, Ransomware Analysis |
| **🐧 Linux & OS** | Kernel Evolution, Arch Linux, Kali Linux, Parrot OS, Immutable OS (NixOS) |
| **🤖 Artificial Intelligence** | LLMs (GPT-4/5, Claude, Grok), AI Ethics, Generative AI, Predictive Analytics |
| **☁️ Cloud & DevOps** | AWS, Kubernetes, DevSecOps, Platform Engineering, SASE, Infrastructure as Code |
| **🔌 IoT & Networking** | Arduino, Raspberry Pi, OpenWrt, RouterOS, eBPF, Software-Defined Networking |

---

## ⏳ Timeline of Technology (2013–Present)

Our archives track the industry's most significant shifts:

*   **2013–2015: The Foundations**
    *   Rise of Ethical Hacking as a mainstream profession.
    *   The birth of Kali Linux and the emergence of critical bugs like *Heartbleed*.
*   **2016–2019: The Cloud & IoT Explosion**
    *   Transition from monolithic architectures to Microservices and Docker.
    *   Securing the "Internet of Things" with Raspberry Pi and custom firmware.
*   **2020–2022: Remote Security & Supply Chains**
    *   Securing the global workforce during the pandemic.
    *   Deep analysis of the *SolarWinds* attack and the rise of *Ransomware-as-a-Service*.
*   **2023–2025: The AI Revolution**
    *   The transition from traditional ML to Generative AI (ChatGPT, Sora, Claude 3).
    *   Integrating AI into defensive security (Kali Purple) and offensive automation.
*   **2026 & Beyond: The Future**
    *   Quantum-resistant cryptography, Edge AI, and autonomous DevSecOps.

---

## 🤖 Automation & Workflow

Run `python New.py` for a read-only archive preview after [installing the dependencies](docs/BLOGGER_PUBLISHING_RUNBOOK.md). The [photo workflow](docs/IMAGE_PIPELINE.md) collects year-wise JPEG and PNG candidates for review. Blogger writes are limited to a separate test blog. Follow the [release checklist](docs/RELEASE_CHECKLIST.md) before deployment.

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---

## ⭐ Star the Project

If you find this archive useful or if it helped you in your learning journey, please consider giving it a **Star**! It helps the project reach more enthusiasts.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Built with ❤️ by the Hack-Under-Root Team
</p>

### Connect Hack Under Root Test from Windows

Use a local checkout of main with Python 3.12. Keep the Google Desktop
client JSON in Downloads. If the consent screen is in Testing, add the
Blogger account as a test user. The Blogger scope can manage blogs on
the consenting account. Prefer an account limited to the test blog.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r scripts/requirements.txt
.\.venv\Scripts\python.exe scripts/connect_test_blog.py
```

Select the Desktop JSON and approve Google consent in the same computer's
browser. The helper checks the test ID, hostname and draft list without
writing posts. Keep ~/.hack-under-root/test-token.json private. Move an
existing token to a private backup before repeating local setup.

For GitHub Actions, sign into GitHub CLI with repository admin access and
append `--github-test` to the last command. This mode replaces four
BLOGGER_* environment secrets and sets BLOGGER_TEST_HOST in
hacrex/Hack-Under-Root's blogger-test environment. It skips local token
storage. If interrupted, repeat to complete all settings. The private
ledger (STATE_REPOSITORY and STATE_TOKEN) and exact article review are
still required for the workflow. Never paste credentials into chat or Git.
