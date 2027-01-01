# SPDX-FileCopyrightText: 2023-2027 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import sys
from abc import abstractmethod
from typing import Protocol, Self, runtime_checkable

__all__ = (
    "Self",
    "SupportsStr",
    "override",
)


@runtime_checkable
class SupportsStr(Protocol):
    """
    A protocol for classes supporting __str__
    """

    @abstractmethod
    def __str__(self) -> str:
        pass


if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing_extensions import override
