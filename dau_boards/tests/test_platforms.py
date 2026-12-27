"""Each board is a platform option on the Hydra search path, found through
this package's entry point with no config directory passed."""

from importlib.resources import files
from pathlib import Path

import pytest
from dau_build.config import resolve_platform

BOARDS = {
    "platforms/dau/dpv1": ("dpv1", "xc7a200tfbg484-2", "DPV1"),
    "platforms/dau/dpv2": ("dpv2", "xc7k325tffg900-2", "DPV2"),
    "platforms/dau/dpv2-sodimm": ("dpv2-sodimm", "xc7k325tffg900-2", "DPV2"),
    "platforms/dau/dpv3": ("dpv3", "xcvu9p-flgb2104-2-i", "DPV3"),
}
REFERENCE = Path(__file__).parents[2] / "docs" / "src" / "reference" / "boards.md"


def packaged_options() -> set[str]:
    group = files("dau_boards.config") / "platform" / "platforms"
    return {f"platforms/{vendor.name}/{board.name.removesuffix('.yaml')}" for vendor in group.iterdir() for board in vendor.iterdir()}


def test_every_packaged_option_is_tested() -> None:
    assert packaged_options() == set(BOARDS)


@pytest.mark.parametrize("option", sorted(BOARDS))
def test_a_board_resolves_from_the_search_path(option: str) -> None:
    platform = resolve_platform(option)
    assert (platform.name, platform.part, platform.platform_id) == BOARDS[option]


@pytest.mark.parametrize("option", sorted(BOARDS))
def test_a_board_states_no_host_facts(option: str) -> None:
    platform = resolve_platform(option)
    assert platform.host_access is None
    assert platform.host_link.expected_link_width is None
    assert platform.host_link.expected_link_speed_gts is None


@pytest.mark.parametrize("option", sorted(BOARDS))
def test_a_board_is_measured(option: str) -> None:
    assert not resolve_platform(option).placeholders


def test_the_sodimm_option_changes_only_the_memory_tier() -> None:
    onboard = resolve_platform("platforms/dau/dpv2")
    sodimm = resolve_platform("platforms/dau/dpv2-sodimm")
    assert sodimm.active_memory_tier == "ddr-sodimm" != onboard.active_memory_tier
    assert sodimm.model_copy(update={"name": onboard.name, "active_memory_tier": onboard.active_memory_tier}) == onboard


@pytest.mark.skipif(not REFERENCE.exists(), reason="the docs are not part of an installed package")
@pytest.mark.parametrize("option", sorted(BOARDS))
def test_the_reference_page_lists_a_board(option: str) -> None:
    rows = [line for line in REFERENCE.read_text().splitlines() if line.startswith(f"| `{option}` ")]
    assert any(f"`{BOARDS[option][1]}`" in row for row in rows)
