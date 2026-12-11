"""Конвертер температур."""


def celsius_to_fahrenheit(celsius):
    """Переводит градусы Цельсия в Фаренгейт."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Переводит градусы Фаренгейта в Цельсий."""
    return (fahrenheit - 32) * 5 / 9
