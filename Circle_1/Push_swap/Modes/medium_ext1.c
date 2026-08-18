/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   medium_ext1.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 15:28:45 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 15:31:02 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

int	find_pos_in_chunk(t_list *lst, int chunk_id, int chunk_size)
{
	int	pos;

	pos = 0;
	while (lst)
	{
		if (lst->data >= chunk_id * chunk_size && lst->data < (chunk_id + 1)
			* chunk_size)
			return (pos);
		pos++;
		lst = lst->next;
	}
	return (-1);
}

void	smart_rotate(t_ctrl *ctrl, int pos)
{
	int	size;

	size = size_list_a(ctrl);
	if (pos <= size / 2)
	{
		while (pos-- > 0)
			rotate_a(ctrl);
	}
	else
	{
		pos = size - pos;
		while (pos-- > 0)
			reverse_rotate_a(ctrl);
	}
}

void	insertion_sort(int *arr, int size)
{
	int	i;
	int	key;
	int	j;

	i = 1;
	while (i < size)
	{
		key = arr[i];
		j = i;
		i++;
		while (--j >= 0 && arr[j] > key)
			arr[j + 1] = arr[j];
		arr[j + 1] = key;
	}
}

void	map_values_to_ranks(t_list *lst, int *arr, int size)
{
	t_list	*tmp;
	int		i;

	tmp = lst;
	while (tmp)
	{
		i = 0;
		while (i < size && arr[i] != tmp->data)
			i++;
		tmp->data = i;
		tmp = tmp->next;
	}
}

void	normalize_list(t_ctrl *ctrl)
{
	int		size;
	int		*arr;
	t_list	*tmp;
	int		i;

	size = size_list_a(ctrl);
	arr = malloc(sizeof(int) * size);
	if (!arr)
		return ;
	tmp = ctrl->first;
	i = 0;
	while (i < size && tmp)
	{
		arr[i] = tmp->data;
		i++;
		tmp = tmp->next;
	}
	insertion_sort(arr, size);
	map_values_to_ranks(ctrl->first, arr, size);
	free(arr);
}
