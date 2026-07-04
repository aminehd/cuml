#
# SPDX-FileCopyrightText: Copyright (c) 2026, NVIDIA CORPORATION.
# SPDX-License-Identifier: Apache-2.0
#

from argparse import Namespace

import pytest

import cuml.benchmark.run_benchmarks as run_benchmarks


def test_handle_print_status_prints_status_and_exits(monkeypatch, capsys):
    args = Namespace(print_status=True, print_algorithms=False, print_datasets=False)
    monkeypatch.setattr(run_benchmarks, "get_status_string", lambda: "mock-status")

    with pytest.raises(SystemExit):
        run_benchmarks._handle_print_commands(args)

    assert capsys.readouterr().out == "mock-status\n"
