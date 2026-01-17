-- phpMyAdmin SQL Dump
-- version 5.1.1deb5ubuntu1
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Czas generowania: 17 Sty 2026, 11:56
-- Wersja serwera: 8.0.44-0ubuntu0.22.04.2
-- Wersja PHP: 8.1.2-1ubuntu2.23

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Baza danych: `howToPoland_db`
--

-- --------------------------------------------------------

--
-- Struktura tabeli dla tabeli `hasztagi`
--

CREATE TABLE `hasztagi` (
  `id` int NOT NULL,
  `nazwa` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Zrzut danych tabeli `hasztagi`
--

INSERT INTO `hasztagi` (`id`, `nazwa`) VALUES
(7, '#biznes'),
(10, '#dzieci'),
(4, '#edukacja'),
(1, '#ekologia'),
(11, '#festyn'),
(12, '#koncert'),
(5, '#kultura'),
(15, '#maraton'),
(3, '#muzyka'),
(14, '#piknik'),
(9, '#rozrywka'),
(2, '#sport'),
(16, '#targi'),
(6, '#technologia'),
(13, '#warsztaty'),
(8, '#zdrowie');

-- --------------------------------------------------------

--
-- Struktura tabeli dla tabeli `projekty`
--

CREATE TABLE `projekty` (
  `id` int NOT NULL,
  `nazwa` varchar(150) NOT NULL,
  `wojewodztwo_id` int DEFAULT NULL,
  `data_rozpoczecia` date NOT NULL,
  `data_zakonczenia` date DEFAULT NULL,
  `opis` text,
  `obserwatorzy` int DEFAULT '0'
) ;

--
-- Zrzut danych tabeli `projekty`
--

INSERT INTO `projekty` (`id`, `nazwa`, `wojewodztwo_id`, `data_rozpoczecia`, `data_zakonczenia`, `opis`, `obserwatorzy`) VALUES
(1, 'Recytowanie dla polski', 10, '2026-11-11', NULL, 'Będzemy recytować wiersze...', 0);

-- --------------------------------------------------------

--
-- Struktura tabeli dla tabeli `projekt_hasztag`
--

CREATE TABLE `projekt_hasztag` (
  `projekt_id` int NOT NULL,
  `hasztag_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Zrzut danych tabeli `projekt_hasztag`
--

INSERT INTO `projekt_hasztag` (`projekt_id`, `hasztag_id`) VALUES
(1, 10),
(1, 14);

-- --------------------------------------------------------

--
-- Struktura tabeli dla tabeli `wojewodztwa`
--

CREATE TABLE `wojewodztwa` (
  `id` int NOT NULL,
  `nazwa` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Zrzut danych tabeli `wojewodztwa`
--

INSERT INTO `wojewodztwa` (`id`, `nazwa`) VALUES
(1, 'dolnośląskie'),
(2, 'kujawsko-pomorskie'),
(5, 'łódzkie'),
(3, 'lubelskie'),
(4, 'lubuskie'),
(6, 'małopolskie'),
(7, 'mazowieckie'),
(8, 'opolskie'),
(9, 'podkarpackie'),
(10, 'podlaskie'),
(11, 'pomorskie'),
(12, 'śląskie'),
(13, 'świętokrzyskie'),
(14, 'warmińsko-mazurskie'),
(15, 'wielkopolskie'),
(16, 'zachodniopomorskie');

--
-- Indeksy dla zrzutów tabel
--

--
-- Indeksy dla tabeli `hasztagi`
--
ALTER TABLE `hasztagi`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nazwa` (`nazwa`);

--
-- Indeksy dla tabeli `projekty`
--
ALTER TABLE `projekty`
  ADD PRIMARY KEY (`id`),
  ADD KEY `wojewodztwo_id` (`wojewodztwo_id`);

--
-- Indeksy dla tabeli `projekt_hasztag`
--
ALTER TABLE `projekt_hasztag`
  ADD PRIMARY KEY (`projekt_id`,`hasztag_id`),
  ADD KEY `hasztag_id` (`hasztag_id`);

--
-- Indeksy dla tabeli `wojewodztwa`
--
ALTER TABLE `wojewodztwa`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nazwa` (`nazwa`);

--
-- AUTO_INCREMENT dla zrzuconych tabel
--

--
-- AUTO_INCREMENT dla tabeli `hasztagi`
--
ALTER TABLE `hasztagi`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT dla tabeli `projekty`
--
ALTER TABLE `projekty`
  MODIFY `id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT dla tabeli `wojewodztwa`
--
ALTER TABLE `wojewodztwa`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- Ograniczenia dla zrzutów tabel
--

--
-- Ograniczenia dla tabeli `projekty`
--
ALTER TABLE `projekty`
  ADD CONSTRAINT `projekty_ibfk_1` FOREIGN KEY (`wojewodztwo_id`) REFERENCES `wojewodztwa` (`id`);

--
-- Ograniczenia dla tabeli `projekt_hasztag`
--
ALTER TABLE `projekt_hasztag`
  ADD CONSTRAINT `projekt_hasztag_ibfk_1` FOREIGN KEY (`projekt_id`) REFERENCES `projekty` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `projekt_hasztag_ibfk_2` FOREIGN KEY (`hasztag_id`) REFERENCES `hasztagi` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
