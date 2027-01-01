# SPDX-FileCopyrightText: 2023-2027 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from pontos.models import Model, StrEnum


class EventName(StrEnum):
    NEW_CVE_RECEIVED = "New CVE Received"
    INITIAL_ANALYSIS = "Initial Analysis"
    REANALYSIS = "Reanalysis"
    CVE_MODIFIED = "CVE Modified"
    MODIFIED_ANALYSIS = "Modified Analysis"
    CVE_TRANSLATED = "CVE Translated"
    VENDOR_COMMENT = "Vendor Comment"
    CVE_SOURCE_UPDATE = "CVE Source Update"
    CPE_DEPRECATION_REMAP = "CPE Deprecation Remap"
    CWE_REMAP = "CWE Remap"
    CVE_REJECTED = "CVE Rejected"
    CVE_UNREJECTED = "CVE Unrejected"
    CVE_CISA_KEV_UPDATE = "CVE CISA KEV Update"
    REFERENCE_TAG_UPDATE = "Reference Tag Update"
    CVE_STATUS_CHANGE = "CVE Status Change"
    DATA_REMEDIATION = "Data Remediation"


@dataclass
class Detail:
    type: str
    action: str | None = None
    old_value: str | None = None
    new_value: str | None = None


@dataclass
class CVEChange(Model):
    cve_id: str
    event_name: EventName
    cve_change_id: UUID
    source_identifier: str
    created: datetime | None = None
    details: list[Detail] | None = None
