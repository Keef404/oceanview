-- Structure seule, extraite d'une sauvegarde du 16/01/2026. Aucune donnée.
-- La table `avis` utilisée par le code n'y figure pas.
SET FOREIGN_KEY_CHECKS=0;

CREATE TABLE `favoris_perso` (
  `ID_Favori` int NOT NULL AUTO_INCREMENT,
  `ID_Utilisateur` int NOT NULL,
  `Nom_Zone` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `Indicateur` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `Date_Ajout` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `Date_Debut` date DEFAULT NULL,
  `Date_Fin` date DEFAULT NULL,
  PRIMARY KEY (`ID_Favori`),
  KEY `ID_Utilisateur` (`ID_Utilisateur`),
  CONSTRAINT `favoris_perso_ibfk_1` FOREIGN KEY (`ID_Utilisateur`) REFERENCES `utilisateur` (`ID_Utilisateur`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `historique` (
  `ID_Log` int NOT NULL AUTO_INCREMENT,
  `Date_Action` datetime DEFAULT CURRENT_TIMESTAMP,
  `Action` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Table_Concernee` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Detail` text COLLATE utf8mb4_general_ci,
  `ID_Utilisateur` int DEFAULT NULL,
  PRIMARY KEY (`ID_Log`),
  KEY `ID_Utilisateur` (`ID_Utilisateur`),
  CONSTRAINT `historique_ibfk_1` FOREIGN KEY (`ID_Utilisateur`) REFERENCES `utilisateur` (`ID_Utilisateur`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `localisation` (
  `ID_Localisation` int NOT NULL AUTO_INCREMENT,
  `Latitude` float(10,6) NOT NULL,
  `Longitude` float(10,6) NOT NULL,
  PRIMARY KEY (`ID_Localisation`),
  UNIQUE KEY `unique_loc` (`Latitude`,`Longitude`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `mesure` (
  `ID_Mesure` int NOT NULL AUTO_INCREMENT,
  `Date_Heure` datetime NOT NULL,
  `Valeur` float DEFAULT NULL,
  `ID_Variable` int DEFAULT NULL,
  `ID_Localisation` int DEFAULT NULL,
  `Jour_Opti` date GENERATED ALWAYS AS (cast(`Date_Heure` as date)) STORED,
  PRIMARY KEY (`ID_Mesure`),
  KEY `ID_Variable` (`ID_Variable`),
  KEY `ID_Localisation` (`ID_Localisation`),
  KEY `idx_covering_stats` (`ID_Variable`,`Date_Heure`,`Valeur`),
  KEY `idx_turbo_graph` (`ID_Variable`,`Jour_Opti`,`Valeur`),
  CONSTRAINT `mesure_ibfk_1` FOREIGN KEY (`ID_Variable`) REFERENCES `variable` (`ID_Variable`),
  CONSTRAINT `mesure_ibfk_2` FOREIGN KEY (`ID_Localisation`) REFERENCES `localisation` (`ID_Localisation`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `utilisateur` (
  `ID_Utilisateur` int NOT NULL AUTO_INCREMENT,
  `Nom_Utilisateur` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `Email` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Mot_de_Passe` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `Role` varchar(20) COLLATE utf8mb4_general_ci DEFAULT 'User',
  PRIMARY KEY (`ID_Utilisateur`),
  UNIQUE KEY `Nom_Utilisateur` (`Nom_Utilisateur`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `variable` (
  `ID_Variable` int NOT NULL AUTO_INCREMENT,
  `Nom` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `Indicateurs` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Unite` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`ID_Variable`),
  UNIQUE KEY `Indicateurs` (`Indicateurs`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

SET FOREIGN_KEY_CHECKS=1;
