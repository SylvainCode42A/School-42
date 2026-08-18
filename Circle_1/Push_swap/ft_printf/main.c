/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   main.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 13:07:21 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 13:07:22 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

int	main(void)
{
	int				a;
	unsigned int	b;
	char			c;
	char			*str;
	void			*ptr;

	a = 42;
	b = 3000;
	c = 'Z';
	str = "Hello, 42!";
	ptr = &a;
	ft_printf("=== Test de ft_printf ===\n");
	ft_printf("Char: %c\n", c);
	ft_printf("String: %s\n", str);
	ft_printf("Int: %d\n", a);
	ft_printf("Int (i): %i\n", a);
	ft_printf("Unsigned: %u\n", b);
	ft_printf("Hex lowercase: %x\n", b);
	ft_printf("Hex uppercase: %X\n", b);
	ft_printf("Pointer: %p\n", ptr);
	ft_printf("Pourcentage: %%\n");
	ft_printf("=========================\n");
	return (0);
}
