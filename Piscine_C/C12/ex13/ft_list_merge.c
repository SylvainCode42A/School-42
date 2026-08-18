/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_merge.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 16:05:17 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/15 12:34:09 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void	ft_putstr(char *str)
{
    int i;

    i = 0;
	while (str[i])
    {
        write(1, &str[i], 1);
        i++;
    }
}

t_list *create_elem(void *data)
{
    t_list *new_node = malloc(sizeof(t_list));
    if (!new_node)
        return NULL;
    new_node->data = data;
    new_node->next = NULL;
    return new_node;
}

void ft_list_merge(t_list **begin_list1, t_list *begin_list2)
{
    if (!begin_list1)
        return ;
    if (!*begin_list1)
    {
        *begin_list1 = begin_list2;
        return ;
    }
    t_list *current = *begin_list1;
    while (current->next != NULL)
    {
        current = current->next;
    }
    current->next = begin_list2;
}

int main (void)
{
    char *tab1[3] = {"A", "B", "C"};
    char *tab2[3] = {"D", "E" ,"F"};

    t_list *node1 = create_elem(tab1[0]);
    t_list *node2 = create_elem(tab1[1]);
    t_list *node3 = create_elem(tab1[2]);
    node1->next = node2;
    node2->next = node3;

    t_list *nodeu1 = create_elem(tab2[0]);
    t_list *nodeu2 = create_elem(tab2[1]);
    t_list *nodeu3 = create_elem(tab2[2]);
    nodeu1->next = nodeu2;
    nodeu2->next = nodeu3;
    
    ft_list_merge(&node1, nodeu1);
    t_list *current = node1;
    while (current != NULL)
    {
        ft_putstr(current->data);
        current = current->next;
    }
    write (1, "\n", 1);
    return 0;
}
