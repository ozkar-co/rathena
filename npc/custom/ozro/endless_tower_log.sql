-- Registro de partidas de la Torre Infinita.
-- Aplicar en la DB del juego antes de cargar el script.

CREATE TABLE IF NOT EXISTS `endless_tower_run` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `party_id` INT(11) UNSIGNED NOT NULL,
  `party_name` VARCHAR(24) NOT NULL,
  `leader_char_id` INT(11) UNSIGNED NOT NULL,
  `leader_name` VARCHAR(30) NOT NULL,
  `started_at` DATETIME NOT NULL,
  `floor_cleared` TINYINT(3) UNSIGNED NOT NULL DEFAULT 0,
  `elapsed_sec` INT(11) UNSIGNED NOT NULL DEFAULT 0,
  `skip_floor` TINYINT(3) UNSIGNED NOT NULL DEFAULT 0,
  `completed` TINYINT(1) NOT NULL DEFAULT 0,
  `ended_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  INDEX `idx_et_rank` (`floor_cleared`, `elapsed_sec`),
  INDEX `idx_et_started` (`started_at`)
) ENGINE=MyISAM;

CREATE TABLE IF NOT EXISTS `endless_tower_member` (
  `run_id` BIGINT UNSIGNED NOT NULL,
  `char_id` INT(11) UNSIGNED NOT NULL,
  `account_id` INT(11) UNSIGNED NOT NULL,
  `char_name` VARCHAR(30) NOT NULL,
  `class` SMALLINT(6) UNSIGNED NOT NULL,
  `base_level` SMALLINT(6) UNSIGNED NOT NULL,
  `job_level` SMALLINT(6) UNSIGNED NOT NULL,
  `guild_id` INT(11) UNSIGNED NOT NULL DEFAULT 0,
  `guild_name` VARCHAR(24) NOT NULL DEFAULT '',
  `joined_at` DATETIME NOT NULL,
  PRIMARY KEY (`run_id`, `char_id`),
  INDEX `idx_et_char` (`char_id`)
) ENGINE=MyISAM;
