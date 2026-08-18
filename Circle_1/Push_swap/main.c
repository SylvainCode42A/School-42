/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   main.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/12 14:38:44 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/24 19:14:21 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

int	main(int argc, char **argv)
{
	t_ctrl	*ctrl;
	
	init_ctrl(&ctrl);

	ft_push_swap(argc, argv, ctrl);
	free_list(&ctrl->first, NULL);
	free(ctrl);
	return (0);
}
