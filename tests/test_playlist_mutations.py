# Copyright (C) 2023- The Tidalapi Developers
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
"""Offline tests for playlist item removal (no TIDAL account needed)."""

from types import SimpleNamespace
from unittest import mock

import tidalapi


def make_playlist(track_ids):
    playlist = tidalapi.UserPlaylist(tidalapi.Session(tidalapi.Config()), None)
    playlist.id = "playlist-id"
    playlist.tracks = mock.Mock(
        return_value=[SimpleNamespace(id=track_id) for track_id in track_ids]
    )
    playlist.remove_by_indices = mock.Mock(return_value=True)
    return playlist


def test_delete_by_id_unknown_id_returns_false_without_remove_call():
    playlist = make_playlist([101, 102])

    assert playlist.delete_by_id(["999"]) is False

    playlist.remove_by_indices.assert_not_called()


def test_delete_by_id_known_id_removes_matching_index():
    playlist = make_playlist([101, 102, 103])

    assert playlist.delete_by_id(["102"]) is True

    playlist.remove_by_indices.assert_called_once_with([1])
