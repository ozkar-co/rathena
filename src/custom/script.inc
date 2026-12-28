// Copyright (c) rAthena Dev Teams - Licensed under GNU GPL
// For more information, see LICENCE in the main folder

/**
 * Custom Script Commands
 * Place the body of custom script commands in this file.
 * Format:
 *	BUILDIN_FUNC(command_name)
 *	{
 *		<code>;
 *	}
 **/

//BUILDIN_FUNC(example)
//{
//	ShowInfo("buildin_example: It works!\n");
//	script_pushint(st,1);
//	return 0;
//}

/// Changes the facing direction of the attached player.
/// When called right after a warp, the direction is applied once the map has loaded.
/// setpcdir <direction>;
BUILDIN_FUNC(setpcdir)
{
	map_session_data* sd;

	if (!script_rid2sd(sd))
		return SCRIPT_CMD_SUCCESS;

	int32 dir = script_getnum(st, 2);

	if (dir < DIR_NORTH || dir >= DIR_MAX) {
		ShowError("buildin_setpcdir: Invalid direction %d specified.\n", dir);
		return SCRIPT_CMD_FAILURE;
	}

	if (sd->state.warping) {
		unit_setdir(sd, static_cast<uint8>(dir), false);
		sd->state.warp_dir = true;
	} else {
		unit_setdir(sd, static_cast<uint8>(dir));
	}

	return SCRIPT_CMD_SUCCESS;
}
