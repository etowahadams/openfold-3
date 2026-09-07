# Copyright 2026 AlQuraishi Laboratory
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Canonical validation-subset codes.

Lives in its own module so both the dataset (which emits the code as a per-example
feature) and the metric code (which reads it back) can import it without a cycle.

Code 0 is reserved for "no subset": training batches, and validation sets configured
without a `validation_subset_file`, fall back to it and emit no subset metrics.
"""

SUBSET_NAME_TO_ID: dict[str, int] = {
    "mcs_rmsd_0-1": 1,
    "mcs_rmsd_1-2": 2,
    "mcs_rmsd_2-5": 3,
    "non_x0926a": 4,
}

SUBSET_ID_TO_NAME: dict[int, str] = {v: k for k, v in SUBSET_NAME_TO_ID.items()}

# Subsets large enough for a thresholded success rate to be meaningful.
# mcs_rmsd_2-5 (n=6) and non_x0926a (n=3) are excluded: a success rate over 6 or 3
# structures quantises to 17% / 33% steps and reads as noise. Their mean lDDT is
# still reported.
SUBSETS_WITH_SUCCESS_RATE: tuple[str, ...] = ("mcs_rmsd_0-1", "mcs_rmsd_1-2")

SUCCESS_LDDT_THRESHOLD = 0.8
