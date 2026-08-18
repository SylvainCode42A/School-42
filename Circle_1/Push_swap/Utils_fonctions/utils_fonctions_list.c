/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   utils_fonctions_list.c                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 12:55:23 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 16:45:10 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

void	free_list(t_list **a, t_list **b)
{
	t_list	*temp;

	while (a && *a)
	{
		temp = (*a)->next;
		free(*a);
		*a = temp;
	}
	while (b && *b)
	{
		temp = (*b)->next;
		free(*b);
		*b = temp;
	}
}

void	print_list(t_list *a)
{
	while (a)
	{
		ft_printf("%d ", (int)a->data);
		a = a->next;
	}
	ft_printf("\n");
}

t_list	*ft_create_elem(int data)
{
	t_list	*node;

	node = malloc(sizeof(t_list));
	if (!node)
		return (NULL);
	node->data = data;
	node->next = NULL;
	return (node);
}

void	ft_lstback(int data, t_ctrl *ctrl)
{
	t_list	*new_node;

	new_node = ft_create_elem(data);
	if (!new_node)
		return ;
	if (!ctrl->last)
	{
		ctrl->first = new_node;
		ctrl->last = new_node;
	}
	else
	{
		ctrl->last->next = new_node;
		ctrl->last = new_node;
	}
}

int	size_list_a(t_ctrl *ctrl)
{
	t_list	*current;
	int		count;

	if (!ctrl)
		return (0);
	current = ctrl->first;
	count = 0;
	while (current)
	{
		count++;
		current = current->next;
	}
	return (count);
}
