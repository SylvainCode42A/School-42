/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_puthex_lower.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 13:06:14 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 13:06:15 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "../ft_printf.h"

int	ft_puthex_lower(unsigned int p)
{
	char	*hex;
	int		count;

	hex = "0123456789abcdef";
	count = 0;
	if (p >= 16)
		count += ft_puthex_lower(p / 16);
	count += write(1, &hex[p % 16], 1);
	return (count);
}
