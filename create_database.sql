-- Création de la base de données
CREATE DATABASE IF NOT EXISTS services_hopital CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

USE services_hopital;

-- Table salles
CREATE TABLE IF NOT EXISTS `salles` (
  `id_salle` int(11) NOT NULL AUTO_INCREMENT,
  `nom_salle` varchar(100) DEFAULT NULL,
  `type_salle` varchar(50) DEFAULT NULL,
  `id_service` int(11) DEFAULT NULL,
  PRIMARY KEY (`id_salle`),
  KEY `id_service` (`id_service`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Table lits
CREATE TABLE IF NOT EXISTS `lits` (
  `id_lit` int(11) NOT NULL AUTO_INCREMENT,
  `numero_lit` varchar(10) DEFAULT NULL,
  `id_salle` int(11) DEFAULT NULL,
  `disponible` tinyint(1) DEFAULT 1,
  PRIMARY KEY (`id_lit`),
  KEY `id_salle` (`id_salle`),
  CONSTRAINT `lits_ibfk_1` FOREIGN KEY (`id_salle`) REFERENCES `salles` (`id_salle`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Table hospitalisations
CREATE TABLE IF NOT EXISTS `hospitalisations` (
  `id_hosp` int(11) NOT NULL AUTO_INCREMENT,
  `id_patient` int(11) DEFAULT NULL,
  `id_lit` int(11) DEFAULT NULL,
  `date_entree` date DEFAULT NULL,
  `date_sortie` date DEFAULT NULL,
  `diagnostic` text DEFAULT NULL,
  `statut` enum('En cours','Clôturée') DEFAULT 'En cours',
  PRIMARY KEY (`id_hosp`),
  KEY `id_patient` (`id_patient`),
  KEY `id_lit` (`id_lit`),
  CONSTRAINT `hospitalisations_ibfk_1` FOREIGN KEY (`id_lit`) REFERENCES `lits` (`id_lit`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;



