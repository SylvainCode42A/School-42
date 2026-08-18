/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_find.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 14:48:46 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 15:04:26 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

int	ft_strcmp(void *s1, void *s2)
{
	int	i;
    char *str1;
    char *str2;

	i = 0;
    str1 = (char *)s1;
    str2 = (char *)s2;
	while (str1[i] != '\0' && str2[i] != '\0')
	{
		if (!(str1[i] == str2[i]))
		{
			return (str1[i] - str2[i]);
		}
		i++;
	}
	return (str1[i] - str2[i]);
}

t_list *ft_list_find(t_list *begin_list, void *data_ref, int (*cmp)(void *, void *))
{
    t_list *current = begin_list;
    while (current != NULL)
    {
        if (!cmp(current->data, data_ref))
            return current;
        current = current->next;
    }
    return NULL;
}

t_list *creat_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

int main (void)
{
    char *strs[3] = {"chat", "chien", "niktamer"};
    char *ref = "chin";
    t_list *node1 = creat_elem(strs[0]);
    t_list *node2 = creat_elem(strs[1]);
    t_list *node3 = creat_elem(strs[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    t_list *current = ft_list_find(node1, ref, ft_strcmp);
    if (current)
        printf ("%s\n", (char *)current->data);
    return 0;
}
