-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: 10 مارس 2026 الساعة 21:37
-- إصدار الخادم: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `delay_forecasting_system`
--

-- --------------------------------------------------------

--
-- بنية الجدول `admin_notifications`
--

CREATE TABLE `admin_notifications` (
  `id` int(11) NOT NULL,
  `title` varchar(200) NOT NULL,
  `message` text NOT NULL,
  `type` enum('info','warning','success','error') NOT NULL DEFAULT 'info',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `admin_notifications`
--

INSERT INTO `admin_notifications` (`id`, `title`, `message`, `type`, `created_at`) VALUES
(1, 'System Started', 'The database for the Intelligent Delay Forecasting System has been created successfully.', 'success', '2026-03-09 19:09:34'),
(2, 'Review Predictions', 'Admin can now monitor all user predictions and system activity.', 'info', '2026-03-09 19:09:34');

-- --------------------------------------------------------

--
-- بنية الجدول `feedback`
--

CREATE TABLE `feedback` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `subject` varchar(200) NOT NULL,
  `message` text NOT NULL,
  `rating` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- بنية الجدول `flight_data`
--

CREATE TABLE `flight_data` (
  `id` int(11) NOT NULL,
  `prediction_id` int(11) NOT NULL,
  `airport_name` varchar(150) NOT NULL,
  `airline_name` varchar(150) DEFAULT NULL,
  `weather_condition` enum('Clear','Cloudy','Rainy','Stormy','Foggy') NOT NULL,
  `airport_traffic` enum('Low','Medium','High') NOT NULL,
  `aircraft_status` enum('Ready','Minor Issue','Technical Issue') NOT NULL,
  `flight_time` enum('Morning','Afternoon','Evening','Night') NOT NULL,
  `travel_season` enum('Normal','Holiday','Peak') NOT NULL DEFAULT 'Normal',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `flight_data`
--

INSERT INTO `flight_data` (`id`, `prediction_id`, `airport_name`, `airline_name`, `weather_condition`, `airport_traffic`, `aircraft_status`, `flight_time`, `travel_season`, `created_at`) VALUES
(1, 1, 'تشة', 'ييي', 'Clear', 'Medium', 'Ready', 'Afternoon', 'Holiday', '2026-03-09 20:12:05');

-- --------------------------------------------------------

--
-- بنية الجدول `hospital_data`
--

CREATE TABLE `hospital_data` (
  `id` int(11) NOT NULL,
  `prediction_id` int(11) NOT NULL,
  `hospital_name` varchar(150) NOT NULL,
  `department_name` varchar(150) DEFAULT NULL,
  `patients_count` int(11) NOT NULL DEFAULT 0,
  `doctors_count` int(11) NOT NULL DEFAULT 0,
  `emergency_cases` int(11) NOT NULL DEFAULT 0,
  `consultation_time` int(11) NOT NULL DEFAULT 0,
  `appointment_time` enum('Morning','Afternoon','Evening') NOT NULL,
  `day_type` enum('Weekday','Weekend','Holiday') NOT NULL DEFAULT 'Weekday',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `hospital_data`
--

INSERT INTO `hospital_data` (`id`, `prediction_id`, `hospital_name`, `department_name`, `patients_count`, `doctors_count`, `emergency_cases`, `consultation_time`, `appointment_time`, `day_type`, `created_at`) VALUES
(1, 5, 'ستتس', 'Cardiology', 18, 8, 13, 19, 'Morning', 'Weekday', '2026-03-09 20:48:35');

-- --------------------------------------------------------

--
-- بنية الجدول `predictions`
--

CREATE TABLE `predictions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `domain` enum('flight','transport','hospital') NOT NULL,
  `delay_status` enum('No Delay','Medium Delay','High Delay') NOT NULL,
  `estimated_delay_minutes` int(11) NOT NULL DEFAULT 0,
  `probability_percentage` decimal(5,2) NOT NULL DEFAULT 0.00,
  `risk_level` enum('Low','Medium','High') NOT NULL DEFAULT 'Low',
  `total_score` int(11) NOT NULL DEFAULT 0,
  `recommendation` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `predictions`
--

INSERT INTO `predictions` (`id`, `user_id`, `domain`, `delay_status`, `estimated_delay_minutes`, `probability_percentage`, `risk_level`, `total_score`, `recommendation`, `created_at`) VALUES
(1, 3, 'flight', 'Medium Delay', 30, 60.00, 'Medium', 40, 'A moderate delay is possible. It is recommended to arrive early and check the latest flight notifications.', '2026-03-09 20:12:05'),
(2, 3, 'transport', 'Medium Delay', 20, 60.00, 'Medium', 45, 'A moderate transport delay is possible. Consider leaving earlier than usual.', '2026-03-09 20:19:35'),
(3, 3, 'transport', 'Medium Delay', 20, 60.00, 'Medium', 55, 'A moderate transport delay is possible. Consider leaving earlier than usual.', '2026-03-09 20:20:46'),
(4, 3, 'transport', 'High Delay', 45, 85.00, 'High', 70, 'There is a high chance of transport delay. It is strongly recommended to plan an alternative route or leave much earlier.', '2026-03-09 20:37:24'),
(5, 3, 'hospital', 'Medium Delay', 20, 60.00, 'Medium', 60, 'A moderate delay is possible. It is recommended to arrive a little early and prepare for a short waiting time.', '2026-03-09 20:48:35');

-- --------------------------------------------------------

--
-- بنية الجدول `transport_data`
--

CREATE TABLE `transport_data` (
  `id` int(11) NOT NULL,
  `prediction_id` int(11) NOT NULL,
  `transport_type` enum('Bus','Train','Taxi','Metro','Private Car') NOT NULL,
  `route_name` varchar(150) DEFAULT NULL,
  `distance_km` int(11) NOT NULL,
  `traffic_level` enum('Low','Medium','High') NOT NULL,
  `weather_condition` enum('Clear','Cloudy','Rainy','Stormy','Foggy') NOT NULL,
  `vehicle_status` enum('Good','Needs Maintenance','Poor') NOT NULL,
  `rush_hour` enum('Yes','No') NOT NULL,
  `road_condition` enum('Good','Moderate','Bad') NOT NULL DEFAULT 'Good',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `transport_data`
--

INSERT INTO `transport_data` (`id`, `prediction_id`, `transport_type`, `route_name`, `distance_km`, `traffic_level`, `weather_condition`, `vehicle_status`, `rush_hour`, `road_condition`, `created_at`) VALUES
(1, 2, 'Bus', 'ةةة', 0, 'Medium', 'Clear', 'Good', 'Yes', 'Moderate', '2026-03-09 20:19:35'),
(2, 3, 'Taxi', 'نننننننن', 0, 'Medium', 'Clear', 'Good', 'Yes', 'Bad', '2026-03-09 20:20:46'),
(3, 4, 'Taxi', 'يتيت', 60, 'Medium', 'Clear', 'Good', 'Yes', 'Moderate', '2026-03-09 20:37:24');

-- --------------------------------------------------------

--
-- بنية الجدول `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `full_name` varchar(150) NOT NULL,
  `email` varchar(150) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('admin','user') NOT NULL DEFAULT 'user',
  `phone` varchar(20) DEFAULT NULL,
  `status` enum('active','inactive','blocked') NOT NULL DEFAULT 'active',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- إرجاع أو استيراد بيانات الجدول `users`
--

INSERT INTO `users` (`id`, `full_name`, `email`, `password`, `role`, `phone`, `status`, `created_at`, `updated_at`) VALUES
(2, 'Jamil Samer', 'jamilahmedsamer@gmail.com', 'scrypt:32768:8:1$YKsnqKHERJEteHWy$bb3a597ef73fd393921cd77e01a92dfa8df5c20ff4820e497600197c97cde6e6e7552555d4e9b86586ed539248bfd9b9e3420d7b5fc568f7286ff296c7de3a52', 'admin', '0779772694', 'active', '2026-03-09 19:31:39', '2026-03-09 19:38:52'),
(3, 'jamil', 'hmedsamer@gmail.com', 'scrypt:32768:8:1$1oJVEDKtWLWOtGWM$e399f27d37c5af9adde926d8224d08dc7296d8563a19f320248bba2a47d3835a102647525e67f79786e889f54ca56ed5c8728d39b747cecb8b9366a30774cf12', 'user', '0779772694', 'active', '2026-03-09 19:39:59', '2026-03-09 23:15:20'),
(4, 'jamill', 'ali@gmail.com', 'scrypt:32768:8:1$3lJ69PsyFMysxXik$4265e87af2c2a1a7503b8438f788bf0632b670bcee1cdbd1439a0de52b7f4444fcf01d3e328cd3b7ced227097a19461ccfaca4a4dbfaa3c9fec357409c9119ce', 'user', '0779772694', 'active', '2026-03-09 21:02:53', '2026-03-09 23:13:43');

-- --------------------------------------------------------

--
-- بنية الجدول `user_activity_logs`
--

CREATE TABLE `user_activity_logs` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `activity_type` varchar(100) NOT NULL,
  `description` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin_notifications`
--
ALTER TABLE `admin_notifications`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `feedback`
--
ALTER TABLE `feedback`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_feedback_user_id` (`user_id`);

--
-- Indexes for table `flight_data`
--
ALTER TABLE `flight_data`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_flight_prediction_id` (`prediction_id`);

--
-- Indexes for table `hospital_data`
--
ALTER TABLE `hospital_data`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_hospital_prediction_id` (`prediction_id`);

--
-- Indexes for table `predictions`
--
ALTER TABLE `predictions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_predictions_user_id` (`user_id`),
  ADD KEY `idx_predictions_domain` (`domain`),
  ADD KEY `idx_predictions_created_at` (`created_at`);

--
-- Indexes for table `transport_data`
--
ALTER TABLE `transport_data`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_transport_prediction_id` (`prediction_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `idx_users_email` (`email`);

--
-- Indexes for table `user_activity_logs`
--
ALTER TABLE `user_activity_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_logs_user_id` (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin_notifications`
--
ALTER TABLE `admin_notifications`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `feedback`
--
ALTER TABLE `feedback`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `flight_data`
--
ALTER TABLE `flight_data`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `hospital_data`
--
ALTER TABLE `hospital_data`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `predictions`
--
ALTER TABLE `predictions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `transport_data`
--
ALTER TABLE `transport_data`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `user_activity_logs`
--
ALTER TABLE `user_activity_logs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- قيود الجداول المُلقاة.
--

--
-- قيود الجداول `feedback`
--
ALTER TABLE `feedback`
  ADD CONSTRAINT `fk_feedback_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- قيود الجداول `flight_data`
--
ALTER TABLE `flight_data`
  ADD CONSTRAINT `fk_flight_prediction` FOREIGN KEY (`prediction_id`) REFERENCES `predictions` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- قيود الجداول `hospital_data`
--
ALTER TABLE `hospital_data`
  ADD CONSTRAINT `fk_hospital_prediction` FOREIGN KEY (`prediction_id`) REFERENCES `predictions` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- قيود الجداول `predictions`
--
ALTER TABLE `predictions`
  ADD CONSTRAINT `fk_predictions_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- قيود الجداول `transport_data`
--
ALTER TABLE `transport_data`
  ADD CONSTRAINT `fk_transport_prediction` FOREIGN KEY (`prediction_id`) REFERENCES `predictions` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- قيود الجداول `user_activity_logs`
--
ALTER TABLE `user_activity_logs`
  ADD CONSTRAINT `fk_logs_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
