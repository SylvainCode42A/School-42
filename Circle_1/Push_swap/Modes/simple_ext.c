/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   simple_ext.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 13:05:09 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 13:05:26 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

int	get_pos_min(t_ctrl *ctrl)
{
	t_list	*current;
	int		min;
	int		pos;
	int		i;

	current = ctrl->first;
	min = current->data;
	pos = 0;
	i = 0;
	while (current)
	{
		if (current->data < min)
		{
			min = current->data;
			pos = i;
		}
		current = current->next;
		i++;
	}
	return (pos);
}

void	simple_mode_large(t_ctrl *ctrl, t_list **b)
{
	int	pos;
	int	count;
	int	size;

	size = ctrl->len_list;
	count = 0;
	while (count < size)
	{
		pos = get_pos_min(ctrl);
		move_min_to_top(ctrl, pos);
		push_a_to_b(b, ctrl);
		count++;
	}
	while (count > 0)
	{
		push_b_to_a(b, ctrl);
		count--;
	}
}

void	move_min_to_top(t_ctrl *ctrl, int pos)
{
	int	size;

	size = size_list_a(ctrl);
	if (pos <= size / 2)
	{
		while (pos--)
			rotate_a(ctrl);
	}
	else
	{
		pos = size - pos;
		while (pos--)
			reverse_rotate_a(ctrl);
	}
}
