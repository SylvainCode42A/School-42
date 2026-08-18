/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list.h                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 15:54:24 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/13 18:09:23 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef FT_LIST_H
# define FT_LIST_H

# include <unistd.h>
# include <stdlib.h>

typedef struct s_list
{
    void *data;
    struct s_list *next;
} t_list;

t_list *ft_create_elem(void *data);
void ft_putnbr(int n);
void ft_list_push_front(t_list **begin_list, void *data);

#endif