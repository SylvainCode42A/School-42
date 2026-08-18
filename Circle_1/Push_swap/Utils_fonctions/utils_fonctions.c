/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   utils_fonctions.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 12:55:48 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 12:55:49 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

void	ft_putfloat(float nb)
{
	int	nb_int;
	int	nb_dec;

	if (nb < 0)
		write(2, "-", 1);
	nb = nb * 100;
	nb_int = (int)nb;
	nb_dec = (int)((nb - nb_int) * 100);
	ft_putnbr(nb_int);
	write(2, ".", 1);
	if (nb_dec < 10)
		write(2, "0", 1);
	ft_putnbr(nb_dec);
	write(2, "%\n", 2);
}

int	ft_strcmp(const char *s1, const char *s2)
{
	size_t	i;

	i = 0;
	if (!s1 || !s2)
		return (1);
	while (s1[i] && s2[i] && s1[i] == s2[i])
		i++;
	return ((unsigned char)s1[i] - (unsigned char)s2[i]);
}

int	parse_int_strict(char *s, int *out)
{
	long	value;

	if (!verify_sign(s))
		return (0);
	value = ft_atol(s);
	if (value < INT_MIN || value > INT_MAX)
		return (0);
	*out = (int)value;
	return (1);
}

long	ft_atol(const char *str)
{
	long	res;
	int		sign;

	res = 0;
	sign = 1;
	if (!str)
		return (0);
	while (*str == ' ' || (*str >= 9 && *str <= 13))
		str++;
	if (*str == '-' || *str == '+')
	{
		if (*str == '-')
			sign = -1;
		str++;
	}
	while (*str >= '0' && *str <= '9')
	{
		res = res * 10 + (*str - '0');
		str++;
	}
	return (res * sign);
}

void	ft_putnbr_fd2(size_t n)
{
	char	c;

	if (n >= 10)
		ft_putnbr_fd2(n / 10);
	c = (n % 10) + '0';
	write(2, &c, 1);
}
