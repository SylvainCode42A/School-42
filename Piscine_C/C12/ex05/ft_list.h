/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list.h                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 20:44:45 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 00:17:32 by sylvain          ###   ########.fr       */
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

void ft_list_push_back(t_list **begin_list, void *data);
void ft_putstr(char *str);
t_list *ft_create_elem(void *data);

#endif