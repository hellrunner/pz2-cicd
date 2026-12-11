"""Конвертер температур."""


def celsius_to_fahrenheit(celsius):
    """Переводит градусы Цельсия в Фаренгейт."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Переводит градусы Фаренгейта в Цельсий."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """Переводит градусы Цельсия в Кельвины."""
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """Переводит Кельвины в градусы Цельсия."""
    return kelvin - 273.15
