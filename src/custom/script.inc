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

/// Sets the card or enchant in a card slot of an equipped item, overwriting
/// the existing one. A card ID of 0 clears the slot.
/// setequipcard(<equipment slot>,<index>,<card id>{,<char id>});
BUILDIN_FUNC(setequipcard)
{
	map_session_data *sd;
	int32 pos, index, id, ep;
	int32 i = -1;

	if (!script_charid2sd(5, sd))
		return SCRIPT_CMD_FAILURE;

	pos = script_getnum(st, 2);
	index = script_getnum(st, 3);
	id = script_getnum(st, 4);

	if (index < 0 || index >= MAX_SLOTS) {
		ShowError("buildin_setequipcard: Invalid card slot index %d.\n", index);
		script_pushint(st, 0);
		return SCRIPT_CMD_FAILURE;
	}

	if (id != 0) {
		std::shared_ptr<item_data> card = item_db.find(id);

		if (card == nullptr || card->type != IT_CARD) {
			ShowError("buildin_setequipcard: Item ID %d is not a card.\n", id);
			script_pushint(st, 0);
			return SCRIPT_CMD_FAILURE;
		}
	}

	if (equip_index_check(pos))
		i = pc_checkequip(sd, equip_bitmask[pos]);

	if (i < 0) {
		ShowError("buildin_setequipcard: No item equipped at pos %d (CID=%d/AID=%d).\n", pos, sd->status.char_id, sd->status.account_id);
		script_pushint(st, 0);
		return SCRIPT_CMD_FAILURE;
	}

	if (itemdb_isspecial(sd->inventory.u.items_inventory[i].card[0])) {
		ShowError("buildin_setequipcard: Cannot edit card slots of a special item (CID=%d/AID=%d).\n", sd->status.char_id, sd->status.account_id);
		script_pushint(st, 0);
		return SCRIPT_CMD_FAILURE;
	}

	ep = sd->inventory.u.items_inventory[i].equip;
	log_pick_pc(sd, LOG_TYPE_SCRIPT, -1, &sd->inventory.u.items_inventory[i]);
	pc_unequipitem(sd, i, 2);
	sd->inventory.u.items_inventory[i].card[index] = id;
	clif_delitem( *sd, i, 1, 3 );
	log_pick_pc(sd, LOG_TYPE_SCRIPT, 1, &sd->inventory.u.items_inventory[i]);
	clif_additem(sd, i, 1, 0);
	pc_equipitem(sd, i, ep);
	script_pushint(st, 1);
	return SCRIPT_CMD_SUCCESS;
}
