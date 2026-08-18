/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_size.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 18:51:53 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/13 19:16:26 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

int ft_list_size(t_list *begin_list)
{
    int size;

    size = 0;
    t_list *current = begin_list;
    while (current != NULL)
    {
        current = current->next;
        size++;
    }
    return size;
}

t_list *ft_create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

int main(void)
{
    int tab[3] = {1, 2, 3};

    t_list *node1 = ft_create_elem(&tab[0]);
    t_list *node2 = ft_create_elem(&tab[1]);
    t_list *node3 = ft_create_elem(&tab[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    int size = ft_list_size(node1);
    printf("%d\n", size);
    return 0;
}
