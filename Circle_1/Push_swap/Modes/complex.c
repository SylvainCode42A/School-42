/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   complex.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/12 14:41:25 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/12 14:42:27 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

static int	normalize(int val, int min_val)
{
	return (val - min_val);
}

void	radix_sort(t_ctrl *ctrl, t_list **b, int i, int min_val)
{
	int	count;
	int	val;

	count = size_list_a(ctrl);
	while (count-- > 0 && ctrl->first)
	{
		val = normalize(ctrl->first->data, min_val);
		if ((val >> i) & 1)
			rotate_a(ctrl);
		else
			push_a_to_b(b, ctrl);
	}
}

void	complex_mode(t_ctrl *ctrl, t_list **b)
{
	int	min_val;
	int	max_val;
	int	max_bit;
	int	i;

	min_val = search_min(ctrl);
	max_val = search_max(ctrl);
	max_bit = size_max_bit(max_val - min_val);
	if (!ctrl || !ctrl->first)
		return ;
	i = 0;
	while (i < max_bit)
	{
		radix_sort(ctrl, b, i, min_val);
		while (*b)
			push_b_to_a(b, ctrl);
		i++;
	}
	free_list(b, NULL);
}
