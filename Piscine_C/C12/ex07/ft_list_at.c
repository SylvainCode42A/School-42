/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_at.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 01:19:24 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 01:26:08 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

t_list *ft_list_at(t_list *begin_list, unsigned int nbr)
{
    unsigned int i;

    i = 0;
    t_list *current = begin_list;
    while (current && i < nbr)
    {
        current = current->next;
        i++;
    }
    return current;
}
