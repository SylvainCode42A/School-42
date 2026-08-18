/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_push_swap_ext2.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 12:02:18 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/13 15:52:52 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

int	verify_double(t_ctrl *ctrl)
{
	t_list	*current;
	t_list	*all_next;

	current = ctrl->first;
	while (current)
	{
		all_next = current->next;
		while (all_next)
		{
			if (current->data == all_next->data)
			{
				write(2, "Error\n", 6);
				return (0);
			}
			all_next = all_next->next;
		}
		current = current->next;
	}
	return (1);
}

static void	init_algos_count(t_ctrl *ctrl, char **algos, size_t **count)
{
	algos[0] = " sa: ";
	count[0] = &ctrl->count_sa;
	algos[1] = " sb: ";
	count[1] = &ctrl->count_sb;
	algos[2] = " ss: ";
	count[2] = &ctrl->count_ss;
	algos[3] = " pa: ";
	count[3] = &ctrl->count_pa;
	algos[4] = " pb: ";
	count[4] = &ctrl->count_pb;
	algos[5] = " ra: ";
	count[5] = &ctrl->count_ra;
	algos[6] = " rb: ";
	count[6] = &ctrl->count_rb;
	algos[7] = " rr: ";
	count[7] = &ctrl->count_rr;
	algos[8] = " rra: ";
	count[8] = &ctrl->count_rra;
	algos[9] = " rrb: ";
	count[9] = &ctrl->count_rrb;
	algos[10] = " rrr: ";
	count[10] = &ctrl->count_rrr;
}

size_t	total_for_bench(t_ctrl *ctrl)
{
	size_t	*count[11];
	char	*algos[11];
	size_t	i;
	size_t	total;

	init_algos_count(ctrl, algos, count);
	total = 0;
	i = 0;
	while (i < 11)
	{
		total += *count[i];
		i++;
	}
	return (total);
}

void	print_op(t_ctrl *ctrl)
{
	char	*algos[11];
	size_t	*count[11];
	size_t	i;

	init_algos_count(ctrl, algos, count);
	i = 0;
	write(2, "[bench]", 8);
	while (i < 5)
	{
		ft_putstr(algos[i]);
		ft_putnbr_fd2(*count[i]);
		i++;
	}
	write(2, "\n[bench]", 9);
	while (i < 11)
	{
		ft_putstr(algos[i]);
		ft_putnbr_fd2(*count[i]);
		i++;
	}
}

void	print_bench(t_ctrl *ctrl)
{
	size_t	total;

	write(2, "[bench] disorder: ", 18);
	ft_putfloat(ctrl->count_disorder);
	write(2, "[bench] strategy: ", 18);
	ft_putstr(ctrl->strat);
	write(2, "\n[bench] total_ops ", 19);
	total = total_for_bench(ctrl);
	ft_putnbr_fd2(total);
	write(2, "\n", 1);
	print_op(ctrl);
	write(2, "\n", 1);
}
