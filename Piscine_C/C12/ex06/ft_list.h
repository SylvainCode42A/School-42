/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list.h                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 00:52:48 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 01:18:31 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef FT_LIST_H
# define FT_LIST_H

# include <unistd.h>
# include <stdlib.h>
# include <stdio.h>

typedef struct s_list
{
    void *data;
    struct s_list *next;
} t_list;

void free_fct(void *str);
void ft_list_clear(t_list *begin_list, void (*free_fct)(void *));

#endif