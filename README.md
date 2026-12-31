# dau boards

Board registry for dau: platform options for FPGA cards

[![Build Status](https://github.com/dau-dev/dau-boards/actions/workflows/build.yaml/badge.svg?branch=main&event=push)](https://github.com/dau-dev/dau-boards/actions/workflows/build.yaml)
[![codecov](https://codecov.io/gh/dau-dev/dau-boards/branch/main/graph/badge.svg)](https://codecov.io/gh/dau-dev/dau-boards)
[![License](https://img.shields.io/github/license/dau-dev/dau-boards)](https://github.com/dau-dev/dau-boards)
[![PyPI](https://img.shields.io/pypi/v/dau-boards.svg)](https://pypi.python.org/pypi/dau-boards)

## Overview

dau-boards is the board registry for the DAU software. Each board is one
yaml file: its part, pins, memory tiers, host bridge and placeable
resource budget, written as Hydra config that instantiates
[dau-build](https://github.com/dau-dev/dau-build)'s platform models.
Installing the package puts every board on the Hydra search path, so
`platform=platforms/dau/dpv1` selects one in any DAU command and no code
names a board.

| Option                              | Card                                    | Part                  | Host link         |
| ----------------------------------- | --------------------------------------- | --------------------- | ----------------- |
| `platforms/dau/dpv1`                | RHS Research NiteFury II (M.2)          | `xc7a200tfbg484-2`    | PCIe x4, XDMA     |
| `platforms/dau/dpv2`                | ALINX AX7325B, onboard DDR3             | `xc7k325tffg900-2`    | PCIe x8, XDMA     |
| `platforms/dau/dpv2-sodimm`         | ALINX AX7325B, the SODIMM as its memory | `xc7k325tffg900-2`    | PCIe x8, XDMA     |
| `platforms/dau/dpv3`                | Silicom fb4CGg3                         | `xcvu9p-flgb2104-2-i` | PCIe x16, XDMA    |
| `platforms/xilinx/ac701`            | AMD AC701 evaluation kit                | `xc7a200tfbg676-2`    | PCIe x4, XDMA     |
| `platforms/digilent/basys3`         | Digilent Basys 3                        | `xc7a35tcpg236-1`     | JTAG to AXI       |
| `platforms/digilent/nexys-a7-100t`  | Digilent Nexys A7-100T                  | `xc7a100tcsg324-1`    | JTAG to AXI       |
| `platforms/digilent/arty-z7-20`     | Digilent Arty Z7-20                     | `xc7z020clg400-1`     | its own processor |
| `platforms/realdigital/aup-zu3-8gb` | Real Digital AUP-ZU3, 8 GB              | `xczu3eg-sfvc784-2-e` | its own processor |

The `dau` boards are measured on hardware. The others are described from
vendor documents for trying the tools on a common board: each names what is
not measured on it. The two on JTAG are for running a small design correctly,
never faster than a host. On the two Zynq boards the host is the board's own Arm
cores, which share their DDR with the design. None of these five has run
on hardware: dau-build has built one design to a bitstream with timing met
on each, and [dau-driver](https://github.com/dau-dev/dau-driver) has no
transport for the JTAG or processor bridge.

A board resolves to a `dau_build.platforms.PlatformDefinition`:

```python
from dau_build.config import resolve_platform

board = resolve_platform("platforms/dau/dpv1")
print(board.part, board.host_link.pcie_lanes, board.width_tiers)
```

```text
xc7a200tfbg484-2 4 (64, 128)
```

## Documentation

The full documentation is at
[dau-dev.github.io/dau-boards](https://dau-dev.github.io/dau-boards/).

- **How-to guides**: [Add a board](docs/src/how-to/add-a-board.md) ·
  [Develop and contribute](docs/src/how-to/develop.md).
- **Reference**: [Boards](docs/src/reference/boards.md): the registered
  boards and what each option states.

## Installation

Requires Python 3.12 or newer.

```bash
pip install dau-boards
```

For development:

```bash
git clone https://github.com/dau-dev/dau-boards.git
cd dau-boards
pip install -e ".[develop]"
```

> [!NOTE]
> This library was generated using [copier](https://copier.readthedocs.io/en/stable/) from the [Base Python Project Template repository](https://github.com/python-project-templates/base).
