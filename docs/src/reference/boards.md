# Boards

Every registered board, as its platform option states it. An option is a
yaml file under `dau_boards/config/platform/platforms/<vendor>/` and
resolves to a `dau_build.platforms.PlatformDefinition`.

The `dpv` names are DAU's platform names. Each one is a commercial card
today, named in its row, and every value in its option is measured on that
card. The other boards are described from vendor documents so the tools can
be tried on a common board. Each names what is not measured on it in
`placeholders`, and dau-build refuses a board with placeholders for a build
that runs the vendor tools until its owner clears them. None of them has
run on hardware: each has one design built to a bitstream with timing met,
and dau-driver has no transport for the JTAG or processor bridge.

| Option                              | Card                           | Part                  | Host link            | Width tiers       | Not measured               |
| ----------------------------------- | ------------------------------ | --------------------- | -------------------- | ----------------- | -------------------------- |
| `platforms/dau/dpv1`                | RHS Research NiteFury II (M.2) | `xc7a200tfbg484-2`    | PCIe x4, XDMA        | 64, 128           | nothing                    |
| `platforms/dau/dpv2`                | ALINX AX7325B                  | `xc7k325tffg900-2`    | PCIe x8, XDMA        | 64, 128, 256, 512 | nothing                    |
| `platforms/dau/dpv2-sodimm`         | ALINX AX7325B                  | `xc7k325tffg900-2`    | PCIe x8, XDMA        | 64, 128, 256, 512 | nothing                    |
| `platforms/dau/dpv3`                | Silicom fb4CGg3                | `xcvu9p-flgb2104-2-i` | PCIe x16, XDMA       | 64, 128, 256, 512 | nothing                    |
| `platforms/xilinx/ac701`            | AMD AC701 evaluation kit       | `xc7a200tfbg676-2`    | PCIe x4, XDMA        | 64, 128           | `width_tiers`, `host_link` |
| `platforms/digilent/basys3`         | Digilent Basys 3               | `xc7a35tcpg236-1`     | JTAG to AXI, 100 MHz | 64                | `host_link`                |
| `platforms/digilent/nexys-a7-100t`  | Digilent Nexys A7-100T         | `xc7a100tcsg324-1`    | JTAG to AXI, 100 MHz | 64                | `host_link`                |
| `platforms/digilent/arty-z7-20`     | Digilent Arty Z7-20            | `xc7z020clg400-1`     | Processor, 100 MHz   | 64                | `ddr_staging`, `host_link` |
| `platforms/realdigital/aup-zu3-8gb` | Real Digital AUP-ZU3, 8 GB     | `xczu3eg-sfvc784-2-e` | Processor, 100 MHz   | 64, 128           | `ddr_staging`, `host_link` |

A PCIe board reaches its host through the XDMA endpoint (`host_link`
carries `pcie_lanes` and an `xdma_personality`). A board with no PCIe
endpoint carries `host_link.jtag_axi` instead: two JTAG to AXI masters on
the board's oscillator, reached over the programming cable at kilobytes a
second. Such a board is for running a design correctly, never faster than a host.
A Zynq board carries `host_link.processor`: the processor system is the
bridge, its Arm cores are the host, and the design reads and writes the
processor's DDR through a slave port, so the host stages data in its own
memory. Its option states estimates of the link's cost terms itself,
because it is its own host. Every board advertises its `platform_id` in the
`PLATFORM_ID` register.

## Memory

| Option                              | Owned block RAM | Shared tiers                                       |
| ----------------------------------- | --------------- | -------------------------------------------------- |
| `platforms/dau/dpv1`                | 1,543,680 bytes | `ddr`, 1 GiB                                       |
| `platforms/dau/dpv2`                | 1,912,320 bytes | `ddr-onboard`, 2 GiB (active); `ddr-sodimm`, 8 GiB |
| `platforms/dau/dpv2-sodimm`         | 1,912,320 bytes | `ddr-onboard`, 2 GiB; `ddr-sodimm`, 8 GiB (active) |
| `platforms/dau/dpv3`                | 9,400,320 bytes | `ddr4-a`, 4 GiB                                    |
| `platforms/xilinx/ac701`            | 1,543,680 bytes | `ddr`, 1 GiB                                       |
| `platforms/digilent/basys3`         | 129,024 bytes   | `mem`, 64 KiB                                      |
| `platforms/digilent/nexys-a7-100t`  | 299,520 bytes   | `mem`, 256 KiB (active); `ddr2`, 128 MiB           |
| `platforms/digilent/arty-z7-20`     | 645,120 bytes   | `ps-ddr`, 512 MiB                                  |
| `platforms/realdigital/aup-zu3-8gb` | 995,328 bytes   | `ps-ddr`, 2 GiB                                    |

`dpv2-sodimm` extends `dpv2` through its defaults list and changes two
fields: `name` and `active_memory_tier`.

The `mem` tiers are block RAM: a board with no memory controller a shell
can build shares that much between the host and a design. The Nexys A7's
`ddr2` tier is declared without a controller, so no shell uses it yet. The
`ps-ddr` tiers are the processor's DDR as the design sees it through a
slave port: all 512 MiB on the Arty Z7, and the low 2 GiB window of the
AUP-ZU3's 8 GB, whose other 6 GB stay the host's.

## Placeable budget

What a design's datapath may place: the part's available resources minus
the shell (the host bridge, the memory controller or shared block RAM, and
the interconnect).

| Option                              | LUT       | DSP   | BRAM36 |
| ----------------------------------- | --------- | ----- | ------ |
| `platforms/dau/dpv1`                | 108,800   | 740   | 335    |
| `platforms/dau/dpv2`                | 158,800   | 840   | 415    |
| `platforms/dau/dpv3`                | 1,112,240 | 6,840 | 2,040  |
| `platforms/xilinx/ac701`            | 102,600   | 740   | 335    |
| `platforms/digilent/basys3`         | 14,800    | 90    | 28     |
| `platforms/digilent/nexys-a7-100t`  | 57,400    | 240   | 65     |
| `platforms/digilent/arty-z7-20`     | 51,200    | 220   | 140    |
| `platforms/realdigital/aup-zu3-8gb` | 67,560    | 360   | 216    |

Each figure comes from a placed build of one design that met timing: at
100 MHz on the Basys 3, Nexys A7, Arty Z7 and AUP-ZU3, and at 125 MHz on
the AC701. On the two Zynq boards the processor system is hard logic, so
their shells take about 2,000 LUTs and no block RAM.

## What an option does not state

How a host reaches a board (`host_access`) and what the link trains at in
that host (`host_link.expected_link_width`, `expected_link_speed_gts`) are
facts about the host. They belong in a host's own option that extends the
board, and a test fails when a board file states them.
