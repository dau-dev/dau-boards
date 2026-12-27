# How to add a board

Adding a board is writing one yaml file. If you find yourself editing
Python to add a board, something is in the wrong place.

The worked template is dau-build's fictional example board,
`platforms/example/probe`. Copy its shape and not its numbers: nothing in
it was measured.

## 1. Write the file

Put it at `dau_boards/config/platform/platforms/<vendor>/<board>.yaml`. The
first line is the package directive, and the target is the platform model:

```yaml
# @package platform

_target_: dau_build.platforms.PlatformDefinition
name: <board>
part: <vendor part>
platform_id: <1-4 ASCII bytes>
width_tiers: [64, 128]
budget:
  _target_: dau_build.platforms.ResourceBudget
  lut: <placeable luts>
  ff: <placeable flip-flops>
  bram36: <placeable bram36 blocks>
  dsp: <placeable dsp slices>
host_link:
  _target_: dau_build.platforms.HostLink
  interface: pcie-xdma
  pcie_lanes: <lanes>
```

Five fields are required: `name`, `part`, `platform_id`, `budget` and
`host_link`. Every other field has a default, and each default is a choice
to check against your board.

Confirm that it resolves:

```bash
python -c 'from dau_build.config import resolve_platform; print(resolve_platform("platforms/<vendor>/<board>"))'
```

To try a board without changing this package, keep the file in a directory
of your own with the same `platform/platforms/<vendor>/` layout and pass
that directory as `config_dir` (or `--config-dir` on a DAU command).

## 2. Budget the placeable area, not the part

`budget` is what a design's datapath may place. Take the tool's available
figures for the part and subtract a reservation for the shell that a design
never prices: the DMA endpoint, the memory controller and the interconnect.
Measure the reservation from a placed build, and say in a comment next to
the number how you got it.

A budget that is too generous does not fail when a design is composed. It
fails at implementation, after the synthesis run the budget was meant to
save.

## 3. Declare the width tiers the memory system can feed

`width_tiers` lists the datapath widths a design may select. The memory
controller's user-interface width bounds it: a board whose controller
presents 128 bits declares `[64, 128]`, and a 512-bit controller declares
all four.

`dau_build.platforms.min_lanes_for_full_rate` gives the sizing rule: a
datapath needs at least `2 * (width / 128)` lanes to consume the read
master at full rate.

## 4. Declare the memory system

Add a `StorageTier` for each memory on the board, with the controller
project for each shared tier, and select one with `active_memory_tier`:

```yaml
storage_tiers:
  - _target_: dau_build.platforms.StorageTier
    name: ddr
    technology: ddr
    capacity_bytes: <bytes>
    access: shared
    mig_prj_xml: |
      <?xml version="1.0" encoding="UTF-8" standalone="no" ?>
      <Project NoOfControllers="1">
        ...
      </Project>
    bandwidth_bytes_per_s: <measured>
```

`mig_prj_xml` is the text of the memory controller project the vendor tool
saved for the board. A DDR build fails when the active tier has no
controller project and capacity; it never uses another board's geometry.

Add `ddr_staging` with the addresses a host stages job data at. Give it two
or more `input_addresses` so that a job can stage the next batch while one
runs.

## 5. Mark what you have not measured

A board file can arrive before its hardware. Name the values that are not
measured:

```yaml
placeholders:
  - budget
  - lane_placements
```

dau-build refuses a board with placeholders for a build that runs the
vendor tools, so a placeholder cannot reach a bitstream. Remove each name
as its value is measured. The boards in this package have none, and
`test_a_board_is_measured` checks that.

## 6. Leave the host out

How a host reaches the board (`host_access`) and what the link trains at
there (`host_link.expected_link_width`, `expected_link_speed_gts`) are not
board facts and do not go in this file. A host gets a platform option of
its own that extends the board, kept with that host's configuration and
passed with `--config-dir`. A board file with one host's bus addresses is
wrong for every other host, and `test_a_board_states_no_host_facts` fails
on one.

## 7. Add it to the tests and the reference

Add the option to `BOARDS` in `dau_boards/tests/test_platforms.py` with its
name, part and platform id, and add its rows to
[the boards reference](../reference/boards.md). The tests fail for a
packaged option that `BOARDS` or the reference page leaves out.
