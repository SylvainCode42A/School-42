/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   simple.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 13:03:17 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 16:27:49 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

void	simple_mode_for_5(t_list **b, t_ctrl *ctrl)
{
	int	pos;

	pos = get_pos_min(ctrl);
	move_min_to_top(ctrl, pos);
	push_a_to_b(b, ctrl);
	pos = get_pos_min(ctrl);
	move_min_to_top(ctrl, pos);
	push_a_to_b(b, ctrl);
	simple_mode_for_3(ctrl);
	push_b_to_a(b, ctrl);
	push_b_to_a(b, ctrl);
}

void	simple_mode_for_4(t_list **b, t_ctrl *ctrl)
{
	int	pos;

	pos = get_pos_min(ctrl);
	move_min_to_top(ctrl, pos);
	push_a_to_b(b, ctrl);
	simple_mode_for_3(ctrl);
	push_b_to_a(b, ctrl);
}

void	simple_mode_for_3(t_ctrl *ctrl)
{
	t_list	*a;
	t_list	*b;
	t_list	*c;

	a = ctrl->first;
	b = ctrl->first->next;
	c = ctrl->first->next->next;
	if (a->data > b->data && b->data > c->data)
	{
		swap_a(ctrl);
		reverse_rotate_a(ctrl);
	}
	else if (a->data > c->data && c->data > b->data)
		rotate_a(ctrl);
	else if (b->data > a->data && a->data > c->data)
		reverse_rotate_a(ctrl);
	else if (b->data > c->data && c->data > a->data)
	{
		swap_a(ctrl);
		rotate_a(ctrl);
	}
	else if (c->data > a->data && a->data > b->data)
		swap_a(ctrl);
}

void	simple_mode_for_2(t_ctrl *ctrl)
{
	if (ctrl->first->data > ctrl->first->next->data)
		swap_a(ctrl);
}

void	simple_mode(t_ctrl *ctrl, t_list **b)
{
	if (ctrl->len_list < 2 || is_sorted(ctrl))
		return ;
	else if (ctrl->len_list == 2)
		simple_mode_for_2(ctrl);
	else if (ctrl->len_list == 3)
		simple_mode_for_3(ctrl);
	else if (ctrl->len_list == 4)
		simple_mode_for_4(b, ctrl);
	else if (ctrl->len_list == 5)
		simple_mode_for_5(b, ctrl);
	else
		simple_mode_large(ctrl, b);
	free_list(b, NULL);
}
