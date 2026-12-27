# Boards

Every registered board, as its platform option states it. An option is a
yaml file under `dau_boards/config/platform/platforms/<vendor>/` and
resolves to a `dau_build.platforms.PlatformDefinition`.

The `dpv` names are DAU's platform names. Each one is a commercial card
today, named in its row.

| Option                      | Card                           | Part                  | PCIe lanes | Width tiers       |
| --------------------------- | ------------------------------ | --------------------- | ---------- | ----------------- |
| `platforms/dau/dpv1`        | RHS Research NiteFury II (M.2) | `xc7a200tfbg484-2`    | 4          | 64, 128           |
| `platforms/dau/dpv2`        | ALINX AX7325B                  | `xc7k325tffg900-2`    | 8          | 64, 128, 256, 512 |
| `platforms/dau/dpv2-sodimm` | ALINX AX7325B                  | `xc7k325tffg900-2`    | 8          | 64, 128, 256, 512 |
| `platforms/dau/dpv3`        | Silicom fb4CGg3                | `xcvu9p-flgb2104-2-i` | 16         | 64, 128, 256, 512 |

Every board reaches its host through the XDMA PCIe endpoint
(`host_link.interface: pcie-xdma`) and advertises its `platform_id`
(`DPV1`, `DPV2`, `DPV3`) in the `PLATFORM_ID` register.

## Memory

| Option                      | Block RAM tier  | DDR tiers                                          |
| --------------------------- | --------------- | -------------------------------------------------- |
| `platforms/dau/dpv1`        | 1,543,680 bytes | `ddr`, 1 GiB                                       |
| `platforms/dau/dpv2`        | 1,912,320 bytes | `ddr-onboard`, 2 GiB; `ddr-sodimm`, 8 GiB          |
| `platforms/dau/dpv2-sodimm` | 1,912,320 bytes | the same two, with `ddr-sodimm` as the active tier |
| `platforms/dau/dpv3`        | 9,400,320 bytes | `ddr4-a`, 4 GiB                                    |

`dpv2-sodimm` extends `dpv2` through its defaults list and changes two
fields: `name` and `active_memory_tier`.

## Placeable budget

What a design's datapath may place: the part's available resources minus
the shell (the PCIe endpoint, the memory controller and the interconnect).

| Option               | LUT       | DSP   | BRAM36 |
| -------------------- | --------- | ----- | ------ |
| `platforms/dau/dpv1` | 108,800   | 740   | 335    |
| `platforms/dau/dpv2` | 158,800   | 840   | 415    |
| `platforms/dau/dpv3` | 1,112,240 | 6,840 | 2,040  |

## What an option does not state

How a host reaches a board (`host_access`) and what the link trains at in
that host (`host_link.expected_link_width`, `expected_link_speed_gts`) are
facts about the host. They belong in a host's own option that extends the
board, and a test fails when a board file states them.
