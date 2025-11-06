from django.db import models
from django.contrib.auth.models import User

class Room(models.Model):
    ROOM_TYPES = [
        ('single', 'Одномісний'),
        ('double', 'Двомісний'),
        ('suite', 'Люкс'),
    ]

    number = models.PositiveIntegerField(unique=True, verbose_name="Номер кімнати")
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES, verbose_name="Тип номеру")
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Ціна за ніч")
    is_available = models.BooleanField(default=True, verbose_name="Доступний")

    class Meta:
        verbose_name = "Номер"
        verbose_name_plural = "Номери"

    def __str__(self):
        return f"Номер {self.number} — {self.get_room_type_display()}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Очікує підтвердження'),
        ('confirmed', 'Підтверджено'),
        ('cancelled', 'Скасовано'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Користувач")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name="Номер")
    check_in = models.DateField(verbose_name="Дата заїзду")
    check_out = models.DateField(verbose_name="Дата виїзду")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"

    def __str__(self):
        return f"{self.user.username} → {self.room} ({self.check_in} → {self.check_out})"

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.check_in and self.check_out and self.check_in >= self.check_out:
            raise ValidationError("Дата виїзду повинна бути пізніше дати заїзду.")


class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, verbose_name="Бронювання")
    amount = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Сума")
    paid_at = models.DateTimeField(auto_now_add=True, verbose_name="Оплачено")

    class Meta:
        verbose_name = "Оплата"
        verbose_name_plural = "Оплати"

    def __str__(self):
        return f"Оплата {self.amount} грн за бронювання #{self.booking.id}"