"""pysteambridge: Steamworks for Python over the flat C API.

Loads Valve's redistributable binary with ctypes and exposes the
Steamworks interfaces directly. One folder, no build step, no compiler,
and nothing outside the standard library.

    from pysteambridge import STEAMWORKS
    api = STEAMWORKS()
    api.initialize()

The attribute layout matches the third-party `SteamworksPy` package,
and the `steamworks` package beside this one re-exports everything
here under that name, so code written against SteamworksPy runs
unchanged under either import:

    from steamworks import STEAMWORKS     # same objects

Eight interfaces are wired: SteamUserStats (leaderboards included),
SteamUser, SteamFriends, SteamApps, SteamUtils, SteamMusic,
SteamScreenshots and SteamRemoteStorage. Steam's callbacks reach
Python through manual dispatch: STEAMWORKS.on() for broadcast ones,
and a `callback=` argument on every asynchronous call. The module
docstring in steamworks.py has the details.

Anything callers import has to be re-exported HERE, not just defined
in steamworks.py: the package shadows the module.
"""
from .steamworks import (
    STEAMWORKS,
    CallbackResult,
    ELeaderboardDataRequest,
    ELeaderboardDisplayType,
    ELeaderboardSortMethod,
    ELeaderboardUploadScoreMethod,
    EFloatingGamepadTextInputMode,
    EGamepadTextInputLineMode,
    EGamepadTextInputMode,
    ENotificationPosition,
    EPersonaState,
    ESteamHardwareType,
    FriendFlags,
    GenericSteamException,
    MissingSteamworksLibraryException,
    SteamConnectionException,
    SteamNotLoadedException,
    SteamNotRunningException,
    UnsupportedPlatformException,
    callback_id,
    library_names,
    override_library,
    python_bits,
    restart_app_if_necessary,
)

__all__ = [
    "STEAMWORKS",
    "CallbackResult",
    "ELeaderboardDataRequest",
    "ELeaderboardDisplayType",
    "ELeaderboardSortMethod",
    "ELeaderboardUploadScoreMethod",
    "EFloatingGamepadTextInputMode",
    "EGamepadTextInputLineMode",
    "EGamepadTextInputMode",
    "ENotificationPosition",
    "EPersonaState",
    "ESteamHardwareType",
    "FriendFlags",
    "GenericSteamException",
    "MissingSteamworksLibraryException",
    "SteamConnectionException",
    "SteamNotLoadedException",
    "SteamNotRunningException",
    "UnsupportedPlatformException",
    "callback_id",
    "library_names",
    "override_library",
    "python_bits",
    "restart_app_if_necessary",
]
