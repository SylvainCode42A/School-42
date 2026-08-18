/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   medium.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/12 14:43:00 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 16:28:04 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

int	find_max_pos(t_list *b)
{
	int	max;
	int	pos;
	int	max_pos;

	if (!b)
		return (-1);
	max = b->data;
	pos = 0;
	max_pos = 0;
	while (b)
	{
		if (b->data > max)
		{
			max = b->data;
			max_pos = pos;
		}
		pos++;
		b = b->next;
	}
	return (max_pos);
}

void	smart_rotate_b(t_ctrl *ctrl, t_list **b, int pos)
{
	int	size;

	size = size_list_b(*b);
	if (pos <= size / 2)
	{
		while (pos-- > 0)
			rotate_b(b, ctrl);
	}
	else
	{
		pos = size - pos;
		while (pos-- > 0)
			reverse_rotate_b(b, ctrl);
	}
}

void	push_chunks_to_b(t_ctrl *ctrl, t_list **b)
{
	int	chunk;
	int	chunk_id;
	int	pos;

	chunk = ft_sqrt(size_list_a(ctrl));
	if (chunk < 2)
		chunk = 2;
	chunk_id = 0;
	while (ctrl->first)
	{
		pos = find_pos_in_chunk(ctrl->first, chunk_id, chunk);
		if (pos == -1)
		{
			chunk_id++;
			continue ;
		}
		if (pos == 0)
		{
			push_a_to_b(b, ctrl);
			if (*b && (*b)->next && (*b)->data < (*b)->next->data)
				rotate_b(b, ctrl);
		}
		else
			smart_rotate(ctrl, pos);
	}
}

void	retrieve_b_to_a(t_ctrl *ctrl, t_list **b)
{
	int	pos;

	while (*b)
	{
		pos = find_max_pos(*b);
		smart_rotate_b(ctrl, b, pos);
		push_b_to_a(b, ctrl);
	}
}

void	medium_mode(t_ctrl *ctrl, t_list **b)
{
	normalize_list(ctrl);
	push_chunks_to_b(ctrl, b);
	retrieve_b_to_a(ctrl, b);
	free_list(b, NULL);
}
