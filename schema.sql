CREATE DATABASE  IF NOT EXISTS `cake_outlet` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `cake_outlet`;
-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: cake_outlet
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cakerequest`
--

DROP TABLE IF EXISTS `cakerequest`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cakerequest` (
  `RequestID` int NOT NULL AUTO_INCREMENT,
  `VarietyID` int DEFAULT NULL,
  `Qty` int DEFAULT NULL,
  `RequiredDate` date DEFAULT NULL,
  `Status` enum('REQUESTED','COMPLETED') DEFAULT 'REQUESTED',
  `CreatedAt` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`RequestID`),
  KEY `VarietyID` (`VarietyID`),
  CONSTRAINT `cakerequest_ibfk_1` FOREIGN KEY (`VarietyID`) REFERENCES `cakevariety` (`VarietyID`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cakerequest`
--

LOCK TABLES `cakerequest` WRITE;
/*!40000 ALTER TABLE `cakerequest` DISABLE KEYS */;
INSERT INTO `cakerequest` VALUES (1,2,5,'2026-01-16','COMPLETED','2026-01-16 04:56:44'),(2,2,5,'2026-01-17','COMPLETED','2026-01-16 04:57:27'),(3,5,10,'2026-01-16','COMPLETED','2026-01-16 05:01:11'),(4,2,6,'2026-01-17','REQUESTED','2026-01-16 07:02:56'),(5,3,3,'2026-01-20','REQUESTED','2026-01-16 09:12:05'),(6,4,3,'2026-01-20','REQUESTED','2026-01-16 09:12:05');
/*!40000 ALTER TABLE `cakerequest` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cakestock`
--

DROP TABLE IF EXISTS `cakestock`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cakestock` (
  `StockID` int NOT NULL AUTO_INCREMENT,
  `VarietyID` int DEFAULT NULL,
  `Quantity` int DEFAULT NULL,
  `MfgDate` date DEFAULT NULL,
  `ExpDate` date DEFAULT NULL,
  `CreatedAt` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`StockID`),
  KEY `VarietyID` (`VarietyID`),
  CONSTRAINT `cakestock_ibfk_1` FOREIGN KEY (`VarietyID`) REFERENCES `cakevariety` (`VarietyID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cakestock`
--

LOCK TABLES `cakestock` WRITE;
/*!40000 ALTER TABLE `cakestock` DISABLE KEYS */;
INSERT INTO `cakestock` VALUES (1,2,5,'2026-01-16','2026-01-22','2026-01-16 04:57:07'),(2,2,5,'2026-01-17','2026-01-22','2026-01-16 04:57:44'),(3,5,9,'2026-01-16','2026-01-22','2026-01-16 05:01:29');
/*!40000 ALTER TABLE `cakestock` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `caketype`
--

DROP TABLE IF EXISTS `caketype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `caketype` (
  `CakeTypeID` int NOT NULL AUTO_INCREMENT,
  `TypeName` varchar(100) NOT NULL,
  `Description` text,
  PRIMARY KEY (`CakeTypeID`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `caketype`
--

LOCK TABLES `caketype` WRITE;
/*!40000 ALTER TABLE `caketype` DISABLE KEYS */;
INSERT INTO `caketype` VALUES (4,'Butter Cake',NULL),(5,'Chocalate Cake',NULL),(6,'Cup Cake (05 pcs)',NULL),(7,'Coffee Cake',NULL);
/*!40000 ALTER TABLE `caketype` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cakevariety`
--

DROP TABLE IF EXISTS `cakevariety`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cakevariety` (
  `VarietyID` int NOT NULL AUTO_INCREMENT,
  `CakeTypeID` int NOT NULL,
  `VarietyName` varchar(150) NOT NULL,
  `PricePerKg` decimal(10,2) NOT NULL DEFAULT '0.00',
  `Description` text,
  PRIMARY KEY (`VarietyID`),
  KEY `CakeTypeID` (`CakeTypeID`),
  CONSTRAINT `cakevariety_ibfk_1` FOREIGN KEY (`CakeTypeID`) REFERENCES `caketype` (`CakeTypeID`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cakevariety`
--

LOCK TABLES `cakevariety` WRITE;
/*!40000 ALTER TABLE `cakevariety` DISABLE KEYS */;
INSERT INTO `cakevariety` VALUES (2,4,'500g',750.00,NULL),(3,4,'01kg',1400.00,NULL),(4,5,'01kg',1500.00,NULL),(5,6,'Butter Cup Cake',500.00,NULL),(6,4,'250g',400.00,NULL),(7,5,'500g',800.00,NULL);
/*!40000 ALTER TABLE `cakevariety` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `customer`
--

DROP TABLE IF EXISTS `customer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customer` (
  `CustomerID` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(150) NOT NULL,
  `ContactNo` varchar(30) DEFAULT NULL,
  `Email` varchar(150) DEFAULT NULL,
  `Address` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`CustomerID`)
) ENGINE=InnoDB AUTO_INCREMENT=28 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customer`
--

LOCK TABLES `customer` WRITE;
/*!40000 ALTER TABLE `customer` DISABLE KEYS */;
INSERT INTO `customer` VALUES (4,'Perera','0769912345','ppp@gmail.com',NULL),(5,'Pamodi','0713562066','pamodi.gamlath@gmail.com','Dodanduwa, Galle'),(7,'Dilini','0769845112','dil@gmail.com','Kelaniya'),(8,'Sanduni','0771231233','sanduni@yahoo.com','Panadura'),(9,'Gayani','0710009998','gayani12@gmail.com','Galle'),(10,'Amali','0113549088','ama@yahoo.com','Colombo 06'),(12,'Nipuni','0782346776','nipuni@gmail.com','Kelaniya'),(13,'Silva','0116753331','silva34@gmail.com','Kelaniya'),(14,'Nimal','0783476543','nimal90@yahoo.com','Kiribathgoda'),(15,'Thilini','0712356743','thilini34@gmail.com','Hikkaduwa'),(16,'Malki','0712344563','malki@gmail.com','Embilipitiya'),(17,'Wasana','0787845576','wasana@gmail.com','Kadawatha'),(18,'Kumudu','0717863331','kumudu66@yahoo.com','Hikkaduwa'),(19,'Isuri','0712398465','isu2000@gmail.com','Kadawatha'),(23,'Jayani','0719834672','jayani@gmail.com','Kiribathgoda'),(24,'Kamal','0771237774','kamal89@gmail.com','Colombo 11'),(25,'Chathuri','0762564311','chathuri@gmail.com','Kelaniya'),(26,'Nuwani','0735671234','nuwani2005@gmail.com','Kelaniya'),(27,'Kamani','0719480032','kamani12@gmail.com','Kadawatha');
/*!40000 ALTER TABLE `customer` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ingredient`
--

DROP TABLE IF EXISTS `ingredient`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ingredient` (
  `IngredientID` int NOT NULL AUTO_INCREMENT,
  `IngredientName` varchar(100) NOT NULL,
  `Unit` varchar(20) NOT NULL,
  PRIMARY KEY (`IngredientID`),
  UNIQUE KEY `IngredientName` (`IngredientName`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ingredient`
--

LOCK TABLES `ingredient` WRITE;
/*!40000 ALTER TABLE `ingredient` DISABLE KEYS */;
INSERT INTO `ingredient` VALUES (1,'Flour','kg'),(3,'Sugar','kg'),(4,'Butter','kg'),(5,'Egg','pcs'),(6,'Vanilla','ml');
/*!40000 ALTER TABLE `ingredient` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ingredientstock`
--

DROP TABLE IF EXISTS `ingredientstock`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ingredientstock` (
  `IngredientID` int NOT NULL,
  `Quantity` decimal(10,2) NOT NULL,
  PRIMARY KEY (`IngredientID`),
  CONSTRAINT `ingredientstock_ibfk_1` FOREIGN KEY (`IngredientID`) REFERENCES `ingredient` (`IngredientID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ingredientstock`
--

LOCK TABLES `ingredientstock` WRITE;
/*!40000 ALTER TABLE `ingredientstock` DISABLE KEYS */;
INSERT INTO `ingredientstock` VALUES (1,14.25),(3,9.25),(4,9.25),(5,7.00),(6,100.00);
/*!40000 ALTER TABLE `ingredientstock` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `invoice`
--

DROP TABLE IF EXISTS `invoice`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `invoice` (
  `InvoiceID` int NOT NULL AUTO_INCREMENT,
  `OrderID` int DEFAULT NULL,
  `InvoiceDate` datetime DEFAULT NULL,
  `TotalAmount` decimal(10,2) DEFAULT NULL,
  `AdvanceAmount` decimal(10,2) DEFAULT NULL,
  `BalanceAmount` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`InvoiceID`),
  KEY `OrderID` (`OrderID`),
  CONSTRAINT `invoice_ibfk_1` FOREIGN KEY (`OrderID`) REFERENCES `orders` (`OrderID`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `invoice`
--

LOCK TABLES `invoice` WRITE;
/*!40000 ALTER TABLE `invoice` DISABLE KEYS */;
INSERT INTO `invoice` VALUES (1,18,'2026-01-14 10:21:23',7500.00,2000.00,0.00),(2,19,'2026-01-14 10:36:59',5800.00,2000.00,0.00),(3,4,'2026-01-14 20:46:13',2900.00,NULL,NULL),(4,5,'2026-01-16 15:40:20',500.00,NULL,NULL);
/*!40000 ALTER TABLE `invoice` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `orderitems`
--

DROP TABLE IF EXISTS `orderitems`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orderitems` (
  `ItemID` int NOT NULL AUTO_INCREMENT,
  `OrderID` int DEFAULT NULL,
  `VarietyID` int DEFAULT NULL,
  `QuantityKg` decimal(5,2) DEFAULT NULL,
  `Pieces` int DEFAULT NULL,
  `Price` decimal(10,2) DEFAULT NULL,
  `LineTotal` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`ItemID`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orderitems`
--

LOCK TABLES `orderitems` WRITE;
/*!40000 ALTER TABLE `orderitems` DISABLE KEYS */;
INSERT INTO `orderitems` VALUES (1,1,4,2.00,NULL,1500.00,3000.00),(2,1,2,3.00,NULL,750.00,2250.00),(3,2,4,2.00,NULL,1500.00,3000.00),(4,2,2,3.00,NULL,750.00,2250.00),(5,3,3,2.00,NULL,1400.00,2800.00),(6,4,4,3.00,NULL,1500.00,4500.00),(7,5,4,2.00,NULL,1500.00,3000.00),(8,6,3,3.00,NULL,1400.00,4200.00),(9,12,2,3.00,NULL,750.00,2250.00),(10,12,4,1.00,NULL,1500.00,1500.00),(11,13,4,3.00,NULL,1500.00,4500.00),(12,13,3,2.00,NULL,1400.00,2800.00),(13,14,3,1.00,NULL,1400.00,1400.00),(14,15,3,2.00,NULL,1400.00,2800.00),(15,16,3,2.00,NULL,1400.00,2800.00),(16,16,4,1.00,NULL,1500.00,1500.00),(17,17,4,4.00,NULL,1500.00,6000.00),(18,18,4,5.00,NULL,1500.00,7500.00),(19,19,3,2.00,NULL,1400.00,2800.00),(20,19,4,2.00,NULL,1500.00,3000.00),(21,20,5,5.00,NULL,500.00,2500.00),(22,21,4,3.00,NULL,1500.00,4500.00);
/*!40000 ALTER TABLE `orderitems` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `orders`
--

DROP TABLE IF EXISTS `orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders` (
  `OrderID` int NOT NULL AUTO_INCREMENT,
  `CustomerID` int DEFAULT NULL,
  `RequiredDate` date DEFAULT NULL,
  `OrderDate` datetime DEFAULT CURRENT_TIMESTAMP,
  `TotalAmount` decimal(10,2) DEFAULT NULL,
  `AdvanceAmount` decimal(10,2) DEFAULT NULL,
  `BalanceAmount` decimal(10,2) DEFAULT NULL,
  `Status` enum('PLACED','CONFIRMED','COMPLETED') DEFAULT 'PLACED',
  PRIMARY KEY (`OrderID`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders`
--

LOCK TABLES `orders` WRITE;
/*!40000 ALTER TABLE `orders` DISABLE KEYS */;
INSERT INTO `orders` VALUES (1,5,'2026-01-20','2026-01-13 15:24:54',5250.00,1000.00,4250.00,'COMPLETED'),(2,8,'2026-01-22','2026-01-13 15:30:33',5250.00,2000.00,3250.00,'COMPLETED'),(3,8,'2026-01-20','2026-01-13 18:16:04',2800.00,500.00,2300.00,'COMPLETED'),(4,14,'2026-01-20','2026-01-13 20:41:15',4500.00,1000.00,3500.00,'COMPLETED'),(5,17,'2026-01-29','2026-01-13 21:58:48',3000.00,500.00,0.00,'COMPLETED'),(6,15,'2026-01-23','2026-01-13 22:10:07',4200.00,1000.00,3200.00,'COMPLETED'),(12,13,'2026-01-21','2026-01-14 05:25:14',3750.00,1000.00,2750.00,'COMPLETED'),(13,19,'2026-01-31','2026-01-14 05:32:35',7300.00,2000.00,5300.00,'CONFIRMED'),(14,14,'2026-01-23','2026-01-14 09:14:36',1400.00,500.00,0.00,'COMPLETED'),(15,24,'2026-01-21','2026-01-14 09:32:37',2800.00,1000.00,0.00,'COMPLETED'),(16,25,'2026-01-29','2026-01-14 09:56:46',4300.00,1000.00,0.00,'COMPLETED'),(17,23,'2026-01-27','2026-01-14 10:12:09',6000.00,1000.00,0.00,'COMPLETED'),(18,24,'2026-01-26','2026-01-14 10:20:54',7500.00,2000.00,0.00,'COMPLETED'),(19,26,'2026-01-26','2026-01-14 10:36:24',5800.00,2000.00,0.00,'COMPLETED'),(20,27,'2026-01-23','2026-01-16 15:01:51',2500.00,1000.00,1500.00,'CONFIRMED'),(21,13,'2026-01-26','2026-01-16 15:25:53',4500.00,0.00,4500.00,'PLACED');
/*!40000 ALTER TABLE `orders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `outletsale`
--

DROP TABLE IF EXISTS `outletsale`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `outletsale` (
  `SaleID` int NOT NULL AUTO_INCREMENT,
  `CustomerID` int DEFAULT NULL,
  `SaleDate` date NOT NULL,
  `PaymentType` enum('Cash','Card') NOT NULL,
  `TotalAmount` decimal(12,2) NOT NULL,
  `InvoiceID` int DEFAULT NULL,
  PRIMARY KEY (`SaleID`),
  KEY `CustomerID` (`CustomerID`),
  CONSTRAINT `outletsale_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customer` (`CustomerID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `outletsale`
--

LOCK TABLES `outletsale` WRITE;
/*!40000 ALTER TABLE `outletsale` DISABLE KEYS */;
INSERT INTO `outletsale` VALUES (4,NULL,'2026-01-14','Cash',2900.00,NULL),(5,NULL,'2026-01-16','Cash',500.00,NULL);
/*!40000 ALTER TABLE `outletsale` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `outletsaledetail`
--

DROP TABLE IF EXISTS `outletsaledetail`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `outletsaledetail` (
  `SaleDetailID` int NOT NULL AUTO_INCREMENT,
  `SaleID` int NOT NULL,
  `VarietyID` int NOT NULL,
  `Quantity` int NOT NULL,
  `Price` decimal(10,2) NOT NULL,
  `Subtotal` decimal(10,2) NOT NULL,
  PRIMARY KEY (`SaleDetailID`),
  KEY `SaleID` (`SaleID`),
  KEY `VarietyID` (`VarietyID`),
  CONSTRAINT `outletsaledetail_ibfk_1` FOREIGN KEY (`SaleID`) REFERENCES `outletsale` (`SaleID`),
  CONSTRAINT `outletsaledetail_ibfk_2` FOREIGN KEY (`VarietyID`) REFERENCES `cakevariety` (`VarietyID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `outletsaledetail`
--

LOCK TABLES `outletsaledetail` WRITE;
/*!40000 ALTER TABLE `outletsaledetail` DISABLE KEYS */;
INSERT INTO `outletsaledetail` VALUES (1,4,3,1,1400.00,1400.00),(2,4,4,1,1500.00,1500.00),(3,5,5,1,500.00,500.00);
/*!40000 ALTER TABLE `outletsaledetail` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `payment`
--

DROP TABLE IF EXISTS `payment`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `payment` (
  `PaymentID` int NOT NULL AUTO_INCREMENT,
  `OrderID` int NOT NULL,
  `PaymentDate` datetime NOT NULL,
  `PaymentType` varchar(20) DEFAULT NULL,
  `Amount` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`PaymentID`),
  KEY `OrderID` (`OrderID`),
  CONSTRAINT `payment_ibfk_1` FOREIGN KEY (`OrderID`) REFERENCES `orders` (`OrderID`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `payment`
--

LOCK TABLES `payment` WRITE;
/*!40000 ALTER TABLE `payment` DISABLE KEYS */;
INSERT INTO `payment` VALUES (1,14,'2026-01-14 09:14:53','ADVANCE',500.00),(2,14,'2026-01-14 09:15:05','BALANCE',900.00),(3,15,'2026-01-14 09:32:52','ADVANCE',1000.00),(4,15,'2026-01-14 09:33:07','BALANCE',1800.00),(5,16,'2026-01-14 09:57:01','ADVANCE',1000.00),(6,16,'2026-01-14 09:57:14','BALANCE',3300.00),(7,17,'2026-01-14 10:12:27','ADVANCE',1000.00),(8,17,'2026-01-14 10:12:42','BALANCE',5000.00),(9,18,'2026-01-14 10:21:08','ADVANCE',2000.00),(10,18,'2026-01-14 10:21:19','BALANCE',5500.00),(11,5,'2026-01-14 10:24:32','ADVANCE',500.00),(12,5,'2026-01-14 10:24:51','BALANCE',2500.00),(13,19,'2026-01-14 10:36:38','ADVANCE',2000.00),(14,19,'2026-01-14 10:36:53','BALANCE',3800.00),(15,20,'2026-01-16 15:02:42','ADVANCE',1000.00);
/*!40000 ALTER TABLE `payment` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `production`
--

DROP TABLE IF EXISTS `production`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `production` (
  `ProductionID` int NOT NULL AUTO_INCREMENT,
  `ProductionDate` date NOT NULL,
  `Purpose` enum('Order','OutletStock') DEFAULT 'OutletStock',
  `Status` enum('Pending','Completed') DEFAULT 'Pending',
  PRIMARY KEY (`ProductionID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `production`
--

LOCK TABLES `production` WRITE;
/*!40000 ALTER TABLE `production` DISABLE KEYS */;
/*!40000 ALTER TABLE `production` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `recipe`
--

DROP TABLE IF EXISTS `recipe`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `recipe` (
  `RecipeID` int NOT NULL AUTO_INCREMENT,
  `VarietyID` int NOT NULL,
  `CreatedDate` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`RecipeID`),
  UNIQUE KEY `VarietyID` (`VarietyID`),
  CONSTRAINT `recipe_ibfk_1` FOREIGN KEY (`VarietyID`) REFERENCES `cakevariety` (`VarietyID`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `recipe`
--

LOCK TABLES `recipe` WRITE;
/*!40000 ALTER TABLE `recipe` DISABLE KEYS */;
INSERT INTO `recipe` VALUES (1,2,'2026-01-15 21:10:31'),(2,3,'2026-01-15 21:26:40');
/*!40000 ALTER TABLE `recipe` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `recipeingredient`
--

DROP TABLE IF EXISTS `recipeingredient`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `recipeingredient` (
  `RecipeIngredientID` int NOT NULL AUTO_INCREMENT,
  `RecipeID` int NOT NULL,
  `IngredientID` int NOT NULL,
  `QtyPerKg` decimal(10,3) NOT NULL,
  PRIMARY KEY (`RecipeIngredientID`),
  UNIQUE KEY `RecipeID` (`RecipeID`,`IngredientID`),
  KEY `IngredientID` (`IngredientID`),
  CONSTRAINT `recipeingredient_ibfk_1` FOREIGN KEY (`RecipeID`) REFERENCES `recipe` (`RecipeID`) ON DELETE CASCADE,
  CONSTRAINT `recipeingredient_ibfk_2` FOREIGN KEY (`IngredientID`) REFERENCES `ingredient` (`IngredientID`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `recipeingredient`
--

LOCK TABLES `recipeingredient` WRITE;
/*!40000 ALTER TABLE `recipeingredient` DISABLE KEYS */;
INSERT INTO `recipeingredient` VALUES (1,1,1,0.125),(2,1,3,0.125),(3,2,1,0.250),(5,2,3,0.250),(6,1,4,0.125),(7,1,5,3.000),(8,2,4,0.250),(9,2,5,4.000);
/*!40000 ALTER TABLE `recipeingredient` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `UserID` int NOT NULL AUTO_INCREMENT,
  `Username` varchar(50) NOT NULL,
  `Password` varchar(255) NOT NULL,
  `Role` enum('Admin','Staff') DEFAULT 'Staff',
  PRIMARY KEY (`UserID`),
  UNIQUE KEY `Username` (`Username`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','admin123','Admin'),(2,'staff','staff123','Staff');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-16 20:49:16
